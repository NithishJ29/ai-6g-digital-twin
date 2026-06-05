// Frontend helper to call ML backend and poll predictions
window.predictHandover = async function(user){
  try{
    const payload = {
      distance: user.distance ||  Math.hypot(user.x - (user.connectedTo?.x||0), user.z - (user.connectedTo?.z||0)),
      sinr: user.sinr || 0,
      throughput: user.throughput || 0,
      latency: user.latency || 0,
      packet_loss: user.packet_loss || 0,
      load: (user.connectedTo && user.connectedTo.load) ? user.connectedTo.load : 0
    };

    const res = await fetch('http://127.0.0.1:8000/predict',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify(payload)
    });
    if(!res.ok) return null;
    const data = await res.json();
    return data;
  }catch(e){
    return null;
  }
}

window.startPredictionPolling = function(users,gNBs,interval=3000){
  if(!Array.isArray(users)) return;

  async function poll(){
    try{
      const promises = users.map(u=> predictHandover(u).then(r=>{
        if(r && typeof r.best_gnb !== 'undefined'){
          u.predictedGnb = r.best_gnb;
          u.predictionConfidence = r.confidence || 0;
        }
      }).catch(()=>{}));

      await Promise.all(promises);
    }catch(e){
      // ignore network errors; predictions will fallback to heuristic
    }
  }

  // initial poll then interval
  poll();
  setInterval(poll, interval);
}

// expose for debugging
window._predictHandover = predictHandover;
