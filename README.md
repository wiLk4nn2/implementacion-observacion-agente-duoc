# Observabilidad del Agente DUOC UC — EP3

Implementación de métricas de observabilidad, trazabilidad y dashboard
de monitoreo sobre el agente conversacional desarrollado en EP1 y EP2.
Permite medir latencia, uso de tokens, herramientas invocadas y detectar
anomalías en tiempo real.

Desarrollado como parte de la Evaluación Parcial N°3 del curso
ISY0101 — Ingeniería de Soluciones con IA.

---

## Requisitos previos

- GitHub Codespaces (recomendado)
- Variable de entorno `GITHUB_TOKEN` configurada automáticamente en Codespaces

---

## Instalación

1. Clona el repositorio:
   git clone https://github.com/tu-usuario/observabilidad-agente-duoc.git
   cd observabilidad-agente-duoc

2. Instala las dependencias:
   pip install -r requirements.txt

---

## Estructura del proyecto

observabilidad-agente-duoc/
├── README.md
├── requirements.txt
├── agente_observabilidad.ipynb   ← Agente EP2 + capa de observabilidad
├── dashboard.py                  ← Dashboard Streamlit de monitoreo
├── docs/
│   └── reglamento_academico_duoc.pdf
├── evidencia/
│   ├── dashboard_completo.png
│   ├── grafico_latencia.png
│   ├── grafico_herramientas.png
│   └── anomalias.png
├── agent_metrics.csv             ← Métricas generadas por el agente
└── agent_logs.log                ← Logs de ejecución

---

## Cómo ejecutar

### Paso 1 — Generar métricas ejecutando el agente

Abre `agente_observabilidad.ipynb` y ejecuta todos los bloques.
Esto realiza:
- Carga y vectorización del Reglamento Académico en FAISS
- Ejecución de 6 consultas de prueba con observabilidad activa
- Generación automática de agent_metrics.csv y agent_logs.log

### Paso 2 — Visualizar el dashboard

En la terminal del Codespace ejecuta:

   streamlit run dashboard.py

Codespaces abrirá automáticamente la URL del dashboard en el navegador.
El dashboard lee el CSV generado en el Paso 1 y muestra:
- KPIs: total de consultas, latencia promedio, tokens, tasa de éxito
- Gráfico de latencia por consulta con umbral de 10s
- Distribución de herramientas utilizadas
- Histograma de distribución de latencias
- Tabla completa de registros
- Detección automática de anomalías

---

## Métricas implementadas

| Métrica | Descripción |
|---|---|
| Latencia (s) | Tiempo total de respuesta por consulta |
| Tokens estimados | Estimación basada en longitud de texto |
| Herramienta usada | buscar_reglamento, resumir_normativa o ninguna |
| Frecuencia de errores | Excepciones capturadas durante la ejecución |
| Tasa de éxito | Porcentaje de consultas sin errores |

---

