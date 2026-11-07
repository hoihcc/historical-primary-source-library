#!/usr/bin/env python3
"""Archive ONLY editor-approved final passes and content-preserving technical editions.

Do not ingest drafts, editorial attempts, or unapproved files. Preserve legacy
source URLs separately; no source-count cap applies to any new article.
"""
from __future__ import annotations
import argparse, hashlib, html, json, re, shutil, zipfile
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
ARTICLE_ROOT = ROOT / 'articles'
RECORDS = ARTICLE_ROOT / 'records'
INBOX = ARTICLE_ROOT / 'inbox'
DEST = ROOT / 'independent-site'
DATA = ROOT / 'data'
RESEARCH = ROOT / 'research' / 'imports'
HSL_HOST = 'https://historical-primary-source-library.pages.dev/'
# Initial approved editions already reside in articles/records. Do not reimport
# superseded drafts even when running with --seed.
INITIAL = {}
CURRENT_INITIAL = {}

def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def strict_slug(text): return bool(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', text))

def copy_immutable(src: Path, dst: Path) -> Path:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        if sha(src) == sha(dst): return dst
        dst = dst.with_name(dst.stem + '__' + sha(src)[:12] + dst.suffix)
    if not dst.exists(): shutil.copyfile(src, dst)
    return dst

def content_fingerprint(path: Path) -> str:
    """Compare editorial content, excluding only added source-viewer controls."""
    soup=BeautifulSoup(path.read_text(encoding='utf8'),'html.parser')
    article=soup.find('article')
    if article is None: raise ValueError(f'No article root in {path}')
    for tag in article.select('a[data-hsl-source]'):
        # The original contextual "Read source" controls were inserted *after*
        # article paragraphs and are not part of the approved prose. Historical
        # hyperlinks already PRESENT inside a paragraph now gain popup attributes
        # without changing their visible words: they MUST remain in the digest.
        if tag.get('data-hsl-route-kind') == 'body-historical-text':
            continue
        label=' '.join(tag.get_text(' ',strip=True).split())
        url=tag.get('href','')
        if (('historical-primary-source-library.pages.dev/source/' in url or url.startswith('/source/'))
                and len(label)<=100
                and re.match(r'^(Read|Source edition|View|Open)\b',label,re.I)):
            tag.decompose()
            continue
        # Do not make an arbitrary existing historical citation disappear
        # from the editorial integrity comparison just because it has a modal.
    for tag in article.find_all(['script','style']): tag.decompose()
    return ' '.join(article.get_text(' ',strip=True).split())

def editorial_digest(path: Path) -> str:
    return hashlib.sha256(content_fingerprint(path).encode('utf8')).hexdigest()

def approve_record(slug, src:Path, classification:str, based_on:str|None=None, set_current=False):
    if classification not in ('final_pass','technical_improvement'):
        raise ValueError(f'Not an approved final/technical edition: {src.name}')
    if not src.is_file() or src.suffix.lower() != '.html':
        raise ValueError(f'Archive requires a complete HTML file: {src}')
    if classification == 'technical_improvement':
        if not based_on: raise ValueError('Technical improvement requires based_on final edition')
        base=RECORDS/slug/'revisions'/based_on
        config=RECORDS/slug/'publication.json'
        expected = editorial_digest(base) if base.is_file() else (json.loads(config.read_text(encoding='utf8')).get('editorial_text_sha256') if config.is_file() else None)
        if not expected:
            raise ValueError(f'Missing approved base edition or editorial fingerprint: {base}')
        if editorial_digest(src) != expected:
            raise ValueError(f'Technical update modified editorial text: {src.name}')
    rec = RECORDS/slug
    revpath=copy_immutable(src,rec/'revisions'/src.name)
    companion=src.with_name(src.stem+'_Square_Embed.txt')
    if companion.is_file(): copy_immutable(companion,rec/'square-embeds'/companion.name)
    config_path=rec/'publication.json'
    publication=json.loads(config_path.read_text(encoding='utf8')) if config_path.exists() else {
        'id':slug,'square_url':None,'current_revision':None,'preferred_title':None,
        'publication_status':'archive_only','archive_policy':'approved_finals_only',
        'approved_editions':[],'updated_by':'manual_publication_registration'}
    if publication.get('archive_policy')!='approved_finals_only':
        raise ValueError('Archive policy must be approved_finals_only')
    approvals=publication.setdefault('approved_editions',[])
    if not any(x['filename']==revpath.name for x in approvals):
        approvals.append({'filename':revpath.name,'classification':classification,
                          'approved':True,**({'based_on':based_on} if based_on else {})})
    if set_current or not publication.get('current_revision'):
        publication['current_revision']=revpath.name
    dump(config_path,publication)
    return revpath

def retain_prior_editions_privately(slug: str, publication: dict) -> None:
    """Keep the current edition as the only active one. ZIP any approved predecessors.

    Private-review ZIPs are NOT deployed to Cloudflare, but they are readable
    by anyone with access to the GitHub repository. Keep the repository private.
    """
    rec=RECORDS/slug
    current=publication.get('current_revision')
    if not current or not (rec/'revisions'/current).is_file():
        raise ValueError(f'Missing current approved edition: {slug}')
    olds=sorted(p for p in (rec/'revisions').glob('*.html') if p.name!=current)
    archive=ARTICLE_ROOT/'private-review'/slug/'approved-prior-editions.zip'
    archive.parent.mkdir(parents=True,exist_ok=True)
    already={}
    if archive.exists():
        with zipfile.ZipFile(archive) as zipped:
            already={n:zipped.read(n) for n in zipped.namelist() if not n.endswith('/') and n!='private-review-manifest.json'}
    prior=publication.setdefault('prior_editions_private_review',[])
    for old in olds:
        raw=old.read_bytes()
        already['revisions/'+old.name]=raw
        digest=hashlib.sha256(raw).hexdigest()
        if not any(x.get('filename')==old.name and x.get('sha256')==digest for x in prior):
            prior.append({'filename':old.name,'sha256':digest})
        companion=rec/'square-embeds'/(old.stem+'_Square_Embed.txt')
        if companion.is_file():
            already['square-embeds/'+companion.name]=companion.read_bytes()
            companion.unlink()
        old.unlink()
    if already:
        manifest=json.dumps({'article_id':slug,'retained_editions':prior,'status':'private_review_not_published'},ensure_ascii=False,indent=2).encode()
        with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as zipped:
            for name in sorted(already):zipped.writestr(name,already[name])
            zipped.writestr('private-review-manifest.json',manifest)
        publication['private_review_archive']=str(archive.relative_to(ROOT))
    publication['approved_editions']=[a for a in publication['approved_editions'] if a.get('filename')==current and a.get('approved') is True]
    publication['active_public_edition_only']=True
    publication['editorial_text_sha256']=editorial_digest(rec/'revisions'/current)

def ingest_initial():
    # All initial approved finals and technical improvements are already versioned.
    # This deliberate no-op prevents re-seeding unapproved intermediate manuscripts.
    return []

def ingest_inbox():
    accepted=[]
    if not INBOX.is_dir():return accepted
    for folder in sorted(INBOX.iterdir()):
        if not folder.is_dir() or not strict_slug(folder.name):continue
        control=folder/'publication.json'
        html_files=sorted(folder.glob('*.html'))
        if not html_files:continue
        if not control.exists():
            print(f'Not archived (approval manifest missing): {folder.name}')
            continue
        settings=json.loads(control.read_text(encoding='utf8'))
        if settings.get('archive_policy')!='approved_finals_only':
            print(f'Not archived (archive_policy missing): {folder.name}')
            continue
        approvals={v['filename']:v for v in settings.get('approved_editions',[])
                   if v.get('approved') is True and v.get('classification') in ('final_pass','technical_improvement')}
        current=settings.get('current_revision')
        if current not in approvals:
            print(f'Not archived (no approved current final edition): {folder.name}')
            continue
        # Intake approvals are explicit, never inferred from a filename or a newer mtime.
        # First add final_pass files, then technical improvements that cite their base.
        ordered=sorted(html_files,key=lambda f: 0 if approvals.get(f.name,{}).get('classification')=='final_pass' else 1)
        for src in ordered:
            metadata=approvals.get(src.name)
            if not metadata:
                print(f'Not archived (draft or unapproved file): {src.name}')
                continue
            target=RECORDS/folder.name/'revisions'/src.name
            is_new=not target.exists() or sha(src)!=sha(target)
            rev=approve_record(folder.name,src,metadata['classification'],
                    metadata.get('based_on'),set_current=src.name==current)
            if is_new:accepted.append(str(src.relative_to(ROOT)))
        if current not in {p.name for p in (RECORDS/folder.name/'revisions').glob('*.html')}:
            raise ValueError(f'Approved current edition was not ingested: {folder.name}/{current}')
        config_path=RECORDS/folder.name/'publication.json'
        cfg=json.loads(config_path.read_text(encoding='utf8'))
        for field in ('square_url','preferred_title','publication_status'):
            if settings.get(field) is not None:cfg[field]=settings[field]
        retain_prior_editions_privately(folder.name,cfg)
        dump(config_path,cfg)
    return accepted

def original_fragment(path):
    raw=path.read_text(encoding='utf8')
    soup=BeautifulSoup(raw,'html.parser')
    article=soup.find('article')
    if not article:raise ValueError(f'No article root in {path}')
    return raw,soup,article

def catalog_sources(soup, slug, version):
    refs=[]
    for a in soup.select('article a[href]'):
        href=a.get('href','').strip()
        if not href:continue
        label=' '.join(a.get_text(' ',strip=True).split())[:220]
        heading=a.find_previous(['h2','h3'])
        section=heading.get_text(' ',strip=True)[:180] if heading else ''
        refs.append({'article_id':slug,'version':version,'href':href,
            'label':label,'section':section,'source_id':a.get('data-hsl-source'),
            'type':'archive_source' if a.get('data-hsl-source') else (
                'external' if urlparse(href).scheme in ['https','http'] else 'internal')})
    return refs

POPUP_SCRIPT_RE=re.compile(r'<script\b[^>]*\bsrc=["\'][^"\']*source-popup\.js["\'][^>]*>\s*</script>', re.I)

def standalone_html(fragment, title, slug, as_site=False, revision=False):
    # Leave the original article's markup, style, wording, artwork and ids intact.
    if as_site:
        up='../../../' if revision else '../../'
        script=f'<script src="{up}library/assets/source-popup.js" data-hsl-base="{up}library/" defer></script>'
        fragment=POPUP_SCRIPT_RE.sub(script,fragment)
        # Repoint only source-viewer fallbacks to the local independent archive.
        fragment=re.sub(
            r'href=["\']https://historical-primary-source-library\.pages\.dev/source/([a-z0-9-]+)/["\']',
            lambda m:f'href="{up}library/source/{m.group(1)}/"',fragment)
        stylesheet=f'<link rel="stylesheet" href="{up}assets/standalone.css">'
        home=f'{up}index.html'; library=f'{up}library/index.html'
    else:
        # A single portable .html remains readable even without JS or Square;
        # ordinary source hyperlinks still work when online.
        fragment=POPUP_SCRIPT_RE.sub('',fragment)
        stylesheet='''<style>
          body{background:#fff;color:#000;margin:0;font-family:Georgia,serif}
          .independent-nav{max-width:850px;margin:0 auto;padding:20px 24px;border-bottom:1px solid #000;font:15px/1.5 Georgia,serif}
          .independent-nav a{color:#000;text-decoration:underline}
          .independent-nav span{margin:0 13px}
          @media print{.independent-nav{display:none}}
        </style>'''
        home=None;library=None
    nav=(f'<nav aria-label="Independent archive navigation" class="independent-nav">'
         + (f'<a href="{home}">Article archive</a><span>·</span><a href="{library}">Historical sources</a>' if as_site
            else '<span>Preserved independent HTML edition</span>')+'</nav>')
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(title)}</title>{stylesheet}</head><body>\n'
            f'{nav}\n{fragment}\n{nav}\n</body></html>\n')

def independent_index(manifest):
    cards='\n'.join('<li><a href="articles/{slug}/index.html">{title}</a>'
        '<span class="index-info">Current publication edition</span></li>'.format(
            slug=html.escape(m['id']),title=html.escape(m['title']))
        for m in manifest)
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HOIHCC — Independent Article Archive</title><link rel="stylesheet" href="assets/standalone.css"></head><body><main class="independent-home"><p class="eyebrow">A preserved research publication</p><h1>Theological &amp; Historical Research</h1><p class="lead">The current, publication-approved technical editions of our historical essays, preserved in full independently of Square Online.</p><div class="rule"></div><h2>Collected articles</h2><ol class="index-list">{cards}</ol><p class="archive-library-link"><a href="library/index.html">Historical Sources &amp; Texts — documentary library</a></p><p class="archive-note">Earlier final passes are retained only for private editorial review; no old editions or unfinished drafts appear here. The active reading editions use ordinary HTML, CSS, and JavaScript.</p></main></body></html>'''
    (DEST/'index.html').write_text(page,encoding='utf8')

CSS='''@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Old+Standard+TT:wght@400;700&display=swap');
*,*::before,*::after{box-sizing:border-box}html{background:#fff}body{margin:0;color:#000;background:#fff;font:19px/1.65 'Old Standard TT',Georgia,serif;overflow-wrap:anywhere}
a{color:#000;text-decoration:underline;text-underline-offset:3px}.independent-nav{max-width:850px;margin:0 auto;border-bottom:1px solid #000;padding:15px 18px;font:15px/1.6 'Old Standard TT',Georgia,serif}
.independent-nav span{margin:0 9px}.independent-home{width:min(840px,100%);padding:65px clamp(20px,5vw,62px) 80px;margin:auto}
.independent-home h1{font:500 clamp(46px,7vw,73px)/1 'Cormorant Garamond',Georgia,serif;margin:20px 0 25px}
.independent-home h2{font:600 37px/1.2 'Cormorant Garamond',Georgia,serif;margin:28px 0}
.independent-home .eyebrow{font-size:14px;letter-spacing:.14em;text-transform:uppercase}
.independent-home .lead{font-size:21px;line-height:1.6}.independent-home .rule{height:1px;background:#000;margin:37px 0}
.independent-home .index-list{padding-left:24px}.independent-home li{padding:14px 0;border-bottom:1px solid #aaa}
.revision-warning{max-width:850px;margin:10px auto;padding:12px 20px;border:1px solid #000;font-size:15px}.index-info{display:block;font-size:14px}.archive-note{font-size:15px;margin-top:45px}.archive-library-link{margin-top:35px}
@media(max-width:540px){.independent-home{padding-top:45px}.independent-home .lead{font-size:19px}}
@media print{.independent-nav{display:none}}
'''

def generate():
    # Build a site that needs no Square, Cloudflare, GitHub, or hosted database.
    if DEST.exists():shutil.rmtree(DEST)
    DEST.mkdir(parents=True)
    shutil.copytree(ROOT/'site',DEST/'library')
    (DEST/'assets').mkdir(exist_ok=True)
    (DEST/'assets'/'standalone.css').write_text(CSS,encoding='utf8')
    (DEST/'.nojekyll').write_text('',encoding='utf8')
    catalog=[];allrefs=[]
    for rec in sorted(RECORDS.iterdir()):
        if not rec.is_dir() or not strict_slug(rec.name):continue
        cfg=json.loads((rec/'publication.json').read_text(encoding='utf8'))
        approvals={x['filename']:x for x in cfg.get('approved_editions',[])
                   if x.get('approved') is True and x.get('classification') in ('final_pass','technical_improvement')}
        versions=sorted((rec/'revisions').glob('*.html'))
        if not versions:continue
        unapproved=[p.name for p in versions if p.name not in approvals]
        if unapproved: raise ValueError(f'Unapproved editorial drafts found in article archive {rec.name}: {unapproved}')
        if len(versions)!=1 or versions[0].name!=cfg.get('current_revision'):
            raise ValueError(f'Only one current approved edition is permitted: {rec.name}')
        if set(approvals)!={versions[0].name}:
            raise ValueError(f'Unapproved or prior editions included in active archive: {rec.name}')
        digest=cfg.get('editorial_text_sha256')
        if not digest or editorial_digest(versions[0])!=digest:
            raise ValueError(f'Editorial text fingerprint mismatch: {rec.name}')
        
        selected=rec/'revisions'/cfg['current_revision']
        if not selected.is_file():raise RuntimeError(f'Current edition missing: {selected}')
        raw,soup,article=original_fragment(selected)
        title=cfg.get('preferred_title') or ' '.join((article.find('h1') or article).get_text(' ',strip=True).split())[:200]
        if not title:raise ValueError(f'Missing title: {selected}')
        revlist=[]
        for version in versions:
            frag,rsoup,ra=original_fragment(version)
            revlist.append({'filename':version.name,'sha256':sha(version),
                            'bytes':version.stat().st_size,'is_current':version==selected,
                            'classification':approvals[version.name]['classification'],
                            'heading_count':len(ra.select('h2')),
                            'image_count':len(ra.select('img'))})
            allrefs+=catalog_sources(rsoup,rec.name,version.name)
        record={'id':rec.name,'title':title,'square_url':cfg.get('square_url'),
             'publication_status':cfg.get('publication_status','archive_only'),
             'current_revision':selected.name,'sha256':sha(selected),
             'revisions':revlist,'source_reference_count':sum(1 for x in allrefs if x['article_id']==rec.name),
             'archive_policy':'approved_finals_only'}
        dump(rec/'manifest.json',record)
        (rec/'standalone.html').write_text(standalone_html(raw,title,rec.name),encoding='utf8')
        article_page=DEST/'articles'/rec.name/'index.html';article_page.parent.mkdir(parents=True,exist_ok=True)
        article_page.write_text(standalone_html(raw,title,rec.name,as_site=True),encoding='utf8')
        # Earlier editions are stored only in articles/private-review/*.zip;
        # never create browsing pages or navigation entries for them.
        catalog.append(record)
    dump(DATA/'archived-articles.json',catalog)
    dump(DATA/'archive-source-references.json',allrefs)
    dump(DEST/'data'/'articles.json',catalog)
    dump(DEST/'data'/'article-sources.json',allrefs)
    independent_index(catalog)
    return catalog,allrefs

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--seed',action='store_true',help='No-op: older drafts are never seeded')
    parser.add_argument('--ingest-only',action='store_true')
    parser.add_argument('--generate-only',action='store_true')
    args=parser.parse_args()
    if args.ingest_only and args.generate_only:parser.error('Choose one phase')
    accepted=ingest_inbox() if not args.generate_only else []
    if args.ingest_only:
        print(f'Intake: {len(accepted)} approved new editions; unfinished drafts excluded.')
        return
    catalog,refs=generate()
    print(f'Article archive: {len(catalog)} complete articles, {sum(len(r["revisions"]) for r in catalog)} preserved revisions, {len(refs)} citation occurrences; {len(accepted)} inbox files registered.')

if __name__=='__main__':main()
