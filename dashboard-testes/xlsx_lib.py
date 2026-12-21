import zipfile,re
import xml.etree.ElementTree as ET
M='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
ns={'m':M}
def load(path):
    z=zipfile.ZipFile(path)
    ss=[''.join(t.text or '' for t in si.iter('{%s}t'%M)) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns)]
    rels={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out={}
    for s in ET.fromstring(z.read('xl/workbook.xml')).find('m:sheets',ns):
        t=rels[s.get('{%s}id'%R)].lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
        rows=[]
        for row in ET.fromstring(z.read(t)).iter('{%s}row'%M):
            d={}
            for c in row.findall('m:c',ns):
                v=c.find('m:v',ns)
                if v is None: continue
                d[re.match(r'[A-Z]+',c.get('r')).group()]=ss[int(v.text)] if c.get('t')=='s' else v.text
            rows.append(d)
        out[s.get('name')]=rows
    return out
