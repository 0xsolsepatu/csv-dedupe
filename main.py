import os

TEXT = """import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const file=readdirSync('/input').find(name=>name.endsWith('.in'));
const text=readFileSync('/input/'+file,'utf8');
const seen=new Set();
const out=[];
let start=0;
for(let i=0;i<=text.length;i++){
  if(i===text.length||text[i]==='\\n'){
    let row=text.slice(start,i);
    if(row.endsWith('\\r'))row=row.slice(0,-1);
    if(i===text.length&&row==='')continue;
    if(out.length===0){out.push(row);start=i+1;continue;}
    if(!seen.has(row)){seen.add(row);out.push(row);}
    start=i+1;
  }
}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+file.replace(/\\.in$/,'.out'),out.join('\\n')+'\\n');
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
