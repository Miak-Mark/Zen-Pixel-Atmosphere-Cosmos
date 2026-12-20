#!/usr/bin/env python3
"""Local-only installer. Run with Zen fully closed, as normal user."""
import argparse, json, os, shutil, tempfile, datetime
from pathlib import Path
BASE=Path(__file__).resolve().parent
if not (BASE/'mod').is_dir() and (BASE.parent/'mod').is_dir(): BASE=BASE.parent  # execução a partir do repositório
MOD='local-zen-pixel-atmosphere-cosmos'
CHBEGIN='/* BEGIN ZEN PIXEL ATMOSPHERE COSMOS CHROME */'
CHEND='/* END ZEN PIXEL ATMOSPHERE COSMOS CHROME */'

def fail(msg): raise SystemExit(msg)
def read(p): return p.read_bytes().decode('utf-8') if p.exists() else ''
def atomic(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(dir=p.parent,prefix='.zpac-')
    try:
        with os.fdopen(fd,'wb') as f: f.write(s.encode('utf-8'))
        if p.exists(): os.chmod(name,p.stat().st_mode & 0o777)
        os.replace(name,p)
    finally:
        if os.path.exists(name): os.unlink(name)
def stripblock(s,b,e):
    if s.count(b)!=s.count(e) or s.count(b)>1: fail('Marcadores inconsistentes; não alterei os arquivos.')
    if b not in s: return s
    i=s.index(b); j=s.index(e,i)+len(e)
    if j < len(s) and s[j]=="\n": j+=1
    return s[:i]+s[j:]
def addblock(s,b): return s+ ('\n' if s and not s.endswith('\n') else '') +b

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('action',choices=['install','fallback','uninstall']); a.add_argument('profile',type=Path); a.add_argument('--apply',action='store_true'); x=a.parse_args()
    if os.geteuid()==0: fail('Não execute com sudo/root.')
    if not all((BASE/'mod'/f).is_file() for f in ('theme.json','preferences.json','chrome.css','readme.md')): fail('Pacote incompleto: extraia o ZIP inteiro e rode o manage.py ao lado da pasta mod.')
    p=x.profile.expanduser().resolve()
    if not (p/'prefs.js').is_file(): fail('Perfil inválido: selecione a pasta do about:support que contém prefs.js.')
    for proc in Path('/proc').glob('[0-9]*/comm'):
        try: name=proc.read_text().strip().lower()
        except OSError: continue
        if name in ('zen','zen-bin','zen-browser','zen-browser-bin') or name.startswith('zen browser'):
            fail('Zen parece estar aberto. Feche todas as janelas e tente novamente.')
    registry=p/'zen-themes.json'; chrome=p/'chrome'; uc=chrome/'userChrome.css'; target=chrome/'zen-themes'/MOD
    for f in (registry,chrome,uc,target,chrome/'zen-themes'):
        if f.is_symlink(): fail(f'Por segurança, link simbólico não suportado: {f}')
    try: mods=json.loads(read(registry) or '{}')
    except ValueError: fail('zen-themes.json inválido; nenhuma alteração feita.')
    if not isinstance(mods,dict): fail('Formato inesperado do registro de mods; nenhuma alteração feita.')
    if MOD in mods and (not isinstance(mods[MOD],dict) or mods[MOD].get('name')!='Zen Pixel Atmosphere Cosmos'): fail('ID local já ocupado; operação cancelada.')
    if target.exists() and any((target/n).is_symlink() for n in ('chrome.css','preferences.json','readme.md','theme.json')): fail('Arquivo do mod local é link simbólico; operação cancelada.')
    if target.exists() and MOD not in mods: fail('Pasta local já existe sem registro; confira manualmente antes de instalar.')
    olduc=read(uc); newuc=stripblock(olduc,CHBEGIN,CHEND)
    if x.action=='install': mods[MOD]={**mods.get(MOD,{}), **json.loads(read(BASE/'mod/theme.json'))}
    elif x.action=='fallback':
        if MOD in mods: mods[MOD]['enabled']=False
        newuc=addblock(newuc,CHBEGIN+'\n'+read(BASE/'mod/chrome.css')+CHEND+'\n')
    else: mods.pop(MOD,None)
    print('Perfil:',p,'\nModo:',x.action,'\nArquivos afetados: registro do mod local e blocos CSS próprios; outros mods e regras serão preservados.')
    if not x.apply: print('SIMULAÇÃO — nada gravado. Repita com --apply se estiver correto.'); return
    stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f'); backup=p/('zpac-backup-'+stamp); backup.mkdir(mode=0o700)
    for f in (registry,uc):
        if f.exists(): shutil.copy2(f,backup/f.name)
    if target.exists(): shutil.copytree(target,backup/'mod-local',symlinks=True)
    if x.action=='install':
        target.mkdir(parents=True,exist_ok=True)
        for n in ('chrome.css','preferences.json','readme.md','theme.json'): atomic(target/n,read(BASE/'mod'/n))
    if x.action=='install' or MOD in json.loads(read(registry) or '{}'): atomic(registry,json.dumps(mods,ensure_ascii=False,indent=2)+'\n')

    if newuc!=olduc: atomic(uc,newuc)
    # Keep local directory on uninstall: no recursive deletion; it is inert without registration.
    if x.action=='uninstall' and target.exists():
        destination=backup/'mod-desativado'; target.rename(destination)
    print('Concluído. Backup:',backup,'\nReabra Zen. Se necessário, desative/ative o mod local para regenerar o CSS.')
if __name__=='__main__': main()

