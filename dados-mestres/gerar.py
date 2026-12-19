import zipfile
from xml.sax.saxutils import escape

F = {1:"1. Levantamento e mapeamento",2:"2. Qualidade dos dados de origem",3:"3. Carga intermediária e banco de controle",
     4:"4. Carga no Protheus Fusão (HML)",5:"5. Desempenho",6:"6. Ciclo das cargas e aceite"}
T = [
(1,"Identificar tamanho e quantidade de registros de cada tabela nas origens Protheus e HMS.","Inventário aprovado, usado como base da reconciliação."),
(1,"Classificar cada tabela como cadastro ou movimento.","Todas as tabelas classificadas, sem pendência."),
(1,"Revisar se há tabelas que não serão utilizadas.","Lista de exclusões aprovada pelas áreas."),
(1,"Validar o De/Para de tabelas (origem e destino).","100% das tabelas do escopo mapeadas."),
(1,"Validar o De/Para de campos (tipo, tamanho, obrigatoriedade, domínio).","Sem perda de tipo ou tamanho. Divergências documentadas."),
(1,"Validar a definição da chave de cada De/Para (ex.: SA1/SA2 por CNPJ, SB1 por EAN).","Chave única e documentada por tabela."),
(1,"Tabela sem chave natural: criar a chave composta.","Chave composta única, sem colisão."),
(1,"Usuários-chave de cada área validam a relação de De/Para.","Aprovação formal registrada."),
(2,"Duplicidade de CNPJ/CPF em clientes e fornecedores (SA1, SA2).","Duplicados tratados ou aprovados antes da carga."),
(2,"Duplicidade de EAN e código em produtos (SB1).","Sem duplicidade, ou com regra de unificação."),
(2,"Nulos e campos obrigatórios vazios.","Tratados ou rejeitados com log."),
(2,"Registro existente nas duas origens (Protheus e HMS).","Regra de precedência aplicada."),
(3,"Carga completa de cada origem na camada intermediária.","Contagem da origem igual à da intermediária."),
(3,"Aplicação do De/Para de campos e tabelas.","Amostra confere campo a campo."),
(3,"Registro com erro na carga.","Rejeitado, registrado em log e sem interromper a carga."),
(3,"Reprocessar o mesmo lote.","Sem duplicidade."),
(3,"Integridade referencial (cliente, loja, grupo, tabelas de apoio).","Sem registros órfãos."),
(4,"Executar o script de importação na empresa 14 (Cobasi e Filiais).","Registros criados e contagem conferida."),
(4,"Executar o script de importação na empresa 15 (Pet Anjo).","Cada registro vai para a empresa e filial corretas."),
(4,"Definir quais tabelas vão por execução automática e quais por script.","Matriz documentada e cumprida."),
(4,"Conferir dados pela tela do Protheus e por consulta SQL.","Dados idênticos aos da camada intermediária."),
(4,"Cadastro feito em PRD pela área e levado ao HML Fusão.","Registro presente no HML e igual ao de PRD."),
(4,"Inclusão, alteração e inativação após a carga.","Alterações propagadas, sem duplicar."),
(4,"Executar processos de negócio com os dados migrados (pedido, nota, compra).","Sem erro de cadastro."),
(5,"Mapear o tempo de importação por quantidade de registros (máquina igual à de PRD).","Tabela de tempo por tabela e volume."),
(5,"Projetar a janela de PRD com base nos tempos medidos.","Janela de virada aprovada."),
(6,"Comparar cada carga com a anterior (erros recorrentes, ganho de qualidade).","Erros da carga anterior corrigidos."),
(6,"Reconciliação final (origem, intermediária, destino).","Divergências zeradas ou aprovadas."),
(6,"Plano de rollback testado em HML.","Ambiente volta ao estado anterior."),
(6,"Aceite das áreas.","Termo de aceite assinado."),
]
P = [
("Quais tabelas serão via execução automática e quais via script?","A definir"),
("Existe alguma tabela que não será utilizada?","A definir"),
("Qual é a chave de cada De/Para?","A definir"),
("Datas das três cargas em HML (diagrama indica março, abril e junho; leitura incerta).","Confirmar"),
("Empresas e filiais do destino (diagrama indica 14 Cobasi e Filiais e 15 Pet Anjo).","Confirmar"),
]

def col(i): return "ABCDEFGHIJ"[i]
def cell(r,c,v,s=0):
    return f'<c r="{col(c)}{r}" t="inlineStr" s="{s}"><is><t xml:space="preserve">{escape(str(v))}</t></is></c>'
def sheet(rows, widths, extra="", freeze=True, last=None):
    cols="".join(f'<col min="{i+1}" max="{i+1}" width="{w}" customWidth="1"/>' for i,w in enumerate(widths))
    pane='<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>' if freeze else ''
    body="".join(f'<row r="{i+1}">{"".join(r)}</row>' for i,r in enumerate(rows))
    af=f'<autoFilter ref="A1:{last}1"/>' if last else ''
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">{pane}<cols>{cols}</cols><sheetData>{body}</sheetData>{af}{extra}</worksheet>'

H=["ID","Fase","Cenário","Resultado esperado","Responsável","Data prevista","Status","Evidência","Observações"]
rows=[[cell(1,i,h,1) for i,h in enumerate(H)]]
for n,(f,c,e) in enumerate(T,1):
    r=n+1
    rows.append([cell(r,0,f"T{n:02d}",2),cell(r,1,F[f],2),cell(r,2,c,2),cell(r,3,e,2),
                 cell(r,4,"",2),cell(r,5,"",2),cell(r,6,"Não iniciado",2),cell(r,7,"",2),cell(r,8,"",2)])
dv=f'<dataValidations count="1"><dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="G2:G{len(T)+1}"><formula1>"Não iniciado,Em execução,Aprovado,Reprovado,Bloqueado"</formula1></dataValidation></dataValidations>'
s1=sheet(rows,[7,32,55,48,18,14,15,25,30],dv,last="I")
prow=[[cell(1,0,"Item",1),cell(1,1,"Situação",1),cell(1,2,"Decisão / responsável",1)]]
for n,(a,b) in enumerate(P,2): prow.append([cell(n,0,a,2),cell(n,1,b,2),cell(n,2,"",2)])
s2=sheet(prow,[80,15,35])
styles='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts>
<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF1F4E78"/></patternFill></fill></fills>
<borders count="2"><border/><border><left style="thin"><color rgb="FFBFBFBF"/></left><right style="thin"><color rgb="FFBFBFBF"/></right><top style="thin"><color rgb="FFBFBFBF"/></top><bottom style="thin"><color rgb="FFBFBFBF"/></bottom></border></borders>
<cellStyleXfs count="1"><xf/></cellStyleXfs>
<cellXfs count="3"><xf/><xf fontId="1" fillId="2" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf borderId="1" applyBorder="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs>
</styleSheet>'''
out="Roteiro_Testes_Dados_Mestres.xlsx"
with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml",'<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>')
    z.writestr("_rels/.rels",'<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    z.writestr("xl/workbook.xml",'<?xml version="1.0" encoding="UTF-8"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Roteiro" sheetId="1" r:id="rId1"/><sheet name="Pendências" sheetId="2" r:id="rId2"/></sheets></workbook>')
    z.writestr("xl/_rels/workbook.xml.rels",'<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
    z.writestr("xl/styles.xml",styles)
    z.writestr("xl/worksheets/sheet1.xml",s1)
    z.writestr("xl/worksheets/sheet2.xml",s2)
print(out)
