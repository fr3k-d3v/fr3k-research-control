import {decide,loadLaya} from './decision.mjs';
import {performance} from 'node:perf_hooks';
const revision=process.env.LAYA_REVISION;
const fixtures=[
 ['Build failed with a compiler syntax error.','build'],
 ['Network request timed out while connecting to a service.','network'],
 ['The device is disconnected and no telemetry is available.','observe'],
 ['A unit test has failed after a source code change.','build'],
 ['DNS resolution failed for a remote service.','network'],
 ['The device reports stale health data; verify connectivity.','observe']
];
const options=['build','network','observe'];
const backend=await loadLaya(revision);
try {
 const rows=[];
 for(let round=0;round<3;round++){
  for(const [i,[state,expected]] of fixtures.entries()){
   const t=performance.now();
   const result=await decide(backend,{id:'fixture-'+round+'-'+i,state,instructions:'Choose the best team: build for compilation and tests, network for transport failures, observe for device evidence.',options},{timeoutMs:30000});
   rows.push({round,expected,result,ms:performance.now()-t});
   if(result.reason==='backend_failure') throw Error('Backend failed; stop benchmark, do not overlap requests.');
  }
 }
 const warm=rows.filter(r=>r.round>0);
 const latencies=warm.map(r=>r.ms).sort((a,b)=>a-b);
 const accepted=warm.filter(r=>r.result.status==='proposal');
 console.log(JSON.stringify({revision,fixtures:rows,summary:{warmSamples:warm.length,accepted:accepted.length,correctAccepted:accepted.filter(r=>r.expected===r.result.proposal.choice).length,p50Ms:latencies[Math.floor((latencies.length-1)*.5)],p95Ms:latencies[Math.ceil(latencies.length*.95)-1]}},null,2));
 if(!accepted.length || accepted.some(r=>r.expected!==r.result.proposal.choice)) process.exitCode=1;
} finally { await backend.close(); }
