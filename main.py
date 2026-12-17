import os

TEXT = """import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const file=readdirSync('/input').find(name=>name.endsWith('.in'));
const lines=readFileSync('/input/'+file,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop();
const [header,...rows]=lines;
const seen=new Set();
const out=[header];
for(const row of rows){
  if(!seen.has(row)){seen.add(row);out.push(row);}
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
