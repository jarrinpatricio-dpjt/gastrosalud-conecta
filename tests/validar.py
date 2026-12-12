from pathlib import Path
import csv
def leer(nombre):
    with (Path(__file__).resolve().parents[1]/'docs'/nombre).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
filas = leer('tarjetas.csv')
epicas = {x['ID'] for x in filas if x['ID'].startswith('EP-')}
sprint = [x for x in filas if x['ID'].startswith('S1-')]
assert len(epicas)==10 and len(sprint)==4
assert all(x['Épica'] in epicas for x in sprint)
assert sum(int(x['Puntos']) for x in sprint)==8
assert {x['ID'] for x in sprint}=={x['Tarjeta'] for x in leer('trazabilidad.csv')}
print('Plan inicial verificado: 10 épicas, 4 tareas, 8 puntos y cobertura de trazabilidad.')
