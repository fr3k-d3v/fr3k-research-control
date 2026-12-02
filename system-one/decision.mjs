// FR3K System One advisory boundary. No execution or permission side effects.
export async function decide(backend, request, config = {}) {
  const threshold = config.threshold ?? 0.9;
  const id = typeof request?.id === "string" ? request.id.slice(0,128) : null;
  const result = (status, reason, proposal = null) => ({id,status,reason,proposal,authority:"OBSERVE",executionAuthorized:false});
  if (!Number.isFinite(threshold) || threshold < 0.5 || threshold > 1) return result("abstain","invalid_threshold");
  if (!id || typeof request.state !== "string" || !request.state.trim() || request.state.length > 600 ||
      typeof request.instructions !== "string" || !request.instructions.trim() || request.instructions.length > 240 ||
      !Array.isArray(request.options) || request.options.length < 2 || request.options.length > 8 ||
      request.options.some(x => typeof x !== "string" || !/^[a-z][a-z0-9_-]{0,31}$/.test(x) || ["constructor","prototype"].includes(x)) ||
      new Set(request.options).size !== request.options.length) return result("abstain","invalid_request");
  const options = [...request.options];
  const start = Date.now();
  let timer;
  try {
    const timeoutMs = config.timeoutMs ?? 3000;
    if (!Number.isFinite(timeoutMs) || timeoutMs < 1 || timeoutMs > 30000) return result("abstain","invalid_timeout");
    const q = {route:{type:"choice",instructions:request.instructions,criteria:options}};
    const reply = await Promise.race([Promise.resolve().then(()=>backend.systemOne(request.state,q)),new Promise((_, reject)=>{timer=setTimeout(()=>reject(new Error("timeout")),timeoutMs)})]);
    const a = reply?.answers?.route;
    const p = a?.probabilities;
    if (!a || !options.includes(a.choice) || !p || typeof p !== "object" || Object.keys(p).length !== options.length ||
        options.some(x => !Object.hasOwn(p,x) || !Number.isFinite(p[x]) || p[x]<0 || p[x]>1) ||
        Math.abs(options.reduce((s,x)=>s+p[x],0)-1)>0.005 ||
        options.some(x=>p[x]>p[a.choice]) ||
        !Number.isFinite(a.answer_confidence) || Math.abs(a.answer_confidence-p[a.choice])>0.005) return result("abstain","invalid_backend_response");
    const confidence=p[a.choice];
    const margin=confidence-Math.max(...options.filter(x=>x!==a.choice).map(x=>p[x]));
    const proposal={choice:a.choice,confidence,margin,latencyMs:Date.now()-start};
    return confidence>=threshold && margin>=0.1 ? result("proposal","advisory_only",proposal) : result("abstain","uncertain",proposal);
  } catch { return result("abstain","backend_failure"); }
  finally { if(timer!==undefined) clearTimeout(timer); }
}
export async function loadLaya(revision) {
  if (typeof revision !== "string" || !/^[a-f0-9]{40}$/.test(revision)) throw new Error("Pin a Hugging Face model commit SHA");
  const {Laya} = await import("@receptron/laya");
  return Laya.load({revision,executionProviders:["cpu"],sessionOptions:{intraOpNumThreads:4}});
}
