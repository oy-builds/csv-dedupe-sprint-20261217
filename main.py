import os

ENTRY = """// main.mjs - one read, one pass, one Set, one write: O(rows).
// Header once unchanged; exact duplicates dropped (whole lines,
// no parsing/trimming), first occurrence + order kept.
import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
const ids=process.argv[2]?[process.argv[2].replace(/\\.in$/,'')]
 :readdirSync('/input').filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));
mkdirSync('/output',{recursive:true});
for(const id of ids){
 const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
 if(lines.at(-1)==='')lines.pop(); // ignore trailing empty line
 if(!lines.length){writeFileSync(`/output/${id}.out`,'');continue}
 const clean=s=>s.endsWith('\\r')?s.slice(0,-1):s; // CRLF in, LF out
 const seen=new Set(),out=[clean(lines[0])];
 for(let i=1;i<lines.length;i++){
  const row=clean(lines[i]),n=seen.size;
  seen.add(row); // size check: one lookup, not has()+add()
  if(seen.size!==n)out.push(row);
 }
 writeFileSync(`/output/${id}.out`,out.join('\\n')+'\\n');
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
print(len(ENTRY))
