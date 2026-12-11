import csv,json,zipfile,sys,re
from datetime import datetime
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def export(source):
    z=zipfile.ZipFile(source)
    selected=[]
    def read(prefix):
        name=max(n for n in z.namelist() if Path(n).name.startswith(prefix) and n.endswith('.csv'))
        selected.append(name)
        return list(csv.DictReader(z.read(name).decode('utf-8-sig').splitlines(),delimiter=';'))
    def num(v):
        try:return int(float(v))
        except (ValueError,TypeError):return None
    events=[{k:(num(r[k]) if k in ('id_evento','temporada') else r[k]) for k in ('id_evento','temporada','campeonato','divisao','categoria')} for r in read('catalogo_')]
    teams=[dict(e=num(r['id_evento']),i=num(r['id_equipe']),n=r['clube']) for r in read('equipes_')]
    keys={(r['e'],r['i']) for r in teams}; assert len(keys)==len(teams)
    games=[dict(e=num(r['id_evento']),a=num(r['id_escudo_mandante']),b=num(r['id_escudo_visitante']),x=num(r['gols_mandante']),y=num(r['gols_visitante']),d=r['data_jogo'],h=r['hora_jogo'],g=r['ginasio'],f=r['nome_fase']) for r in read('jogos_')]
    assert all((r['e'],r['a']) in keys and (r['e'],r['b']) in keys for r in games)
    standings=[]
    for r in read('classificacao_geral_v021_'):
        m=re.search(r'/escudo/(\d+)\.',r['url_escudo']); i=int(m[1]) if m else None
        standings.append(dict(e=num(r['id_evento']),i=i,n=r['clube'],p=r['posicao'],pts=num(r['pontos']),j=num(r['jogos']),v=num(r['vitorias']),emp=num(r['empates']),der=num(r['derrotas']),gp=num(r['gols_pro']),gc=num(r['gols_contra']),sg=num(r['saldo_gols'])))
    data=dict(events=events,teams=teams,games=games,standings=standings,source='ADM Futsal / FPFS',updated=' / '.join(sorted({datetime.strptime(m,'%Y%m%d').strftime('%d/%m/%Y') for n in selected for m in re.findall(r'_(\d{8})_\d{6}',n)},key=lambda x:datetime.strptime(x,'%d/%m/%Y'))) or 'data de coleta não informada')
    (root/'data/local.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    print({k:len(data[k]) for k in ['events','teams','games','standings']},'classificações sem vínculo:',sum((r['e'],r['i']) not in keys for r in standings))
if __name__=='__main__':export(sys.argv[1])
