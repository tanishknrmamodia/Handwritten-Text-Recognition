import csv, argparse

def edit_distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        next_row=[i]
        for j,y in enumerate(b,1):
            next_row.append(min(next_row[-1]+1,row[j]+1,row[j-1]+(x!=y)))
        row=next_row
    return row[-1]

def normalize(s): return ' '.join(s.lower().split())
def metrics(reference,prediction):
    r,p=normalize(reference),normalize(prediction)
    return {'CER':edit_distance(r,p)/max(1,len(r)), 'WER':edit_distance(r.split(),p.split())/max(1,len(r.split()))}

def run(manifest,output):
    from pathlib import Path
    from PIL import Image
    from recognition import recognize
    from correction import correct
    rows=[]
    with open(manifest,encoding='utf-8') as f:
        for item in csv.DictReader(f):
            path=Path(manifest).parent/item['image']
            with Image.open(path) as img: raw=recognize(img,item.get('single_line','').lower()=='true')
            fixed,_=correct(raw)
            a=metrics(item['literal_reference'],raw); b=metrics(item['corrected_reference'],raw); c=metrics(item['corrected_reference'],fixed)
            rows.append({**item,'raw':raw,'corrected':fixed,'literal_CER':a['CER'],'literal_WER':a['WER'],'before_CER':b['CER'],'before_WER':b['WER'],'after_CER':c['CER'],'after_WER':c['WER']})
    if not rows: raise ValueError('Manifest is empty')
    with open(output,'w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    for key in ['literal_CER','literal_WER','before_CER','before_WER','after_CER','after_WER']:
        print(key, round(sum(r[key] for r in rows)/len(rows)*100,2),'% (macro average)')
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--manifest',default='sample_inputs/manifest.csv');parser.add_argument('--output',default='sample_outputs/evaluation.csv');a=parser.parse_args();run(a.manifest,a.output)
