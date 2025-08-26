import React, { useEffect, useState } from "react";

function Alertas() {
  const [alertas, setAlertas] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:5000/alertas_todos")
      .then(res => res.json())
      .then(data => setAlertas(data.alertas));
  }, []);

  return (
    <div style={{textAlign:"center", marginTop:"50px"}}>
      <h1>🚨 Todos os Alertas</h1>
      {alertas.length > 0 ? (
        alertas.map((a, i) => <p key={i} style={{color:"red"}}>{a}</p>)
      ) : (
        <p style={{color:"green"}}>✅ Sem alertas até agora!</p>
      )}
    </div>
  )
}

export default Alertas;
