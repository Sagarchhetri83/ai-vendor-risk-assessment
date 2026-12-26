import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";
import fs from "node:fs/promises";
const path=process.argv[2]; const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path)); const risk=wb.worksheets.getItem("AI Risk Register"); const dash=wb.worksheets.getItem("Executive Dashboard"); 
const read=(sh,a)=>sh.getRange(a).values[0][0]; const snap=(row)=>[read(risk,"I"+row),read(risk,"J"+row),read(dash,"C8"),read(dash,"C9")];
const base=risk.getRange("G6:H11").values; const results=[]; const scoreBand=n=>n<=5?"Low":n<=10?"Moderate":n<=15?"High":"Critical";
const scenarios=[[6,3,4,"R1 likelihood lowered if less frequent input"],[7,3,4,"R2 alternative likelihood, uncertainty is not incident frequency"],[8,4,4,"R3 higher consequence if unsupported refund claims"],[9,4,4,"R4 increased likelihood with broader access"],[10,3,4,"R5 unavailable manual fallback"],[11,3,3,"R6 lower impact with bounded ordinary support scope"]];
for(const [row,l,i,scenario] of scenarios){
 risk.getRange("G"+row+":H"+row).values=[[l,i]]; wb.recalculate();const obs=snap(row);const scores=base.map(([a,b],j)=>j===row-6?l*i:a*b);const expected=[l*i,scoreBand(l*i),scores.filter(n=>n>=16).length,scores.filter(n=>n>=11&&n<=15).length];results.push({scenario,row,inputs:[l,i],expected,observed:obs,pass:JSON.stringify(obs)===JSON.stringify(expected)});risk.getRange("G"+row+":H"+row).values=[base[row-6]];wb.recalculate();
}
const restored=risk.getRange("G6:H11").values;const final=[...dash.getRange("C6:C15").values.flat()];
console.log(JSON.stringify({engine:"Artifact Tool imported saved XLSX; in-memory changes, not desktop Excel",tests:results,restored:JSON.stringify(base)===JSON.stringify(restored),final,passed:results.filter(x=>x.pass).length,total:results.length},null,2));
