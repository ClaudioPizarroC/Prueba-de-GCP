// Pega esto en frontend/pages/index.js

import { useState, useEffect } from 'react';

export default function Home() {
  const [apiData, setApiData] = useState(null);
  const [loading, setLoading] = useState(true);

  // Obtiene la URL de la API desde las variables de entorno
  // (La definimos en docker-compose.yml)
  const apiUrl = process.env.NEXT_PUBLIC_API_URL;

  useEffect(() => {
    // Llama a nuestra API de Flask
    fetch(`${apiUrl}/api/ping`)
      .then(response => response.json())
      .then(data => {
        setApiData(data);
        setLoading(false);
      })
      .catch(error => {
        console.error("Error al conectar con la API:", error);
        setApiData({ message: "Error al conectar con la API de Flask" });
        setLoading(false);
      });
  }, [apiUrl]); // Se ejecuta cuando 'apiUrl' está disponible

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial' }}>
      <h1>Prueba de Aplicación (Docker Compose)</h1>
      <h2>Frontend (Next.js)</h2>
      <hr />
      <h2>Respuesta del Backend (Flask):</h2>
      {loading ? (
        <p>Cargando datos desde el backend...</p>
      ) : (
        <div style={{ background: '#f0f0f0', padding: '10px', borderRadius: '5px' }}>
          <p><strong>Mensaje:</strong> {apiData.message}</p>
          <p><strong>Contador de Visitas (desde DB):</strong> {apiData.visitas_a_la_api}</p>
        </div>
      )}
    </div>
  );
}