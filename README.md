# AECODE · Pitch Deck VC / Demo Day

Presentación web interactiva del pitch de inversión de **AECODE** — lista para
jurado de aceleradora, inversionista ángel o VC. Deck 16:9 responsive, oscuro/premium
con el design system **oficial de AECODE** (Manrope · navy `#0E1121` · violeta/azul · verde),
logos reales y **gráficas interactivas** (revenue, mix, margen, embudo GTM, uso de fondos).

> **Aprende · Aplica · Construye mejor.** Acelera la adopción tecnológica en construcción.

---

## Cómo verlo

Es **un solo archivo sin dependencias**. Opciones:

- **Local:** abre `index.html` en el navegador (doble clic).
- **Servidor local** (recomendado para que carguen los logos):
  ```bash
  python -m http.server 8000
  # abre http://localhost:8000
  ```
- **GitHub Pages:** sube el repo y activa Pages sobre la rama `main` (carpeta raíz).
  Incluye `.nojekyll` para que se sirvan correctamente los assets de `brand/`.

## Cómo regenerarlo

El HTML se genera desde un script de Python (sin build de JS, sin npm):

```bash
python build_deck.py    # -> index.html
```

Edita el contenido, los datos o las gráficas en `build_deck.py` y vuelve a correrlo.

## Controles

| Tecla / acción | Función |
|---|---|
| `←` `→` / `Espacio` / scroll / swipe | Navegar slides |
| `N` | Guion del orador (presenter notes) |
| `O` | Índice (todas las slides) |
| `T` | Tema (mixto · oscuro · claro) |
| `P` | Auto-play |
| `F` | Pantalla completa |
| `Esc` | Cerrar índice / guion |

## Estructura del deck

**Pitch (21 slides):** Hook · Oportunidad · Por qué ahora · Problema · Dolor · Solución ·
Producto · Innovación IA · Mercado · Modelo B2B2C · Modelo de negocio · Tracción ·
Comunidad y validación · Go To Market · NSM · Diferenciación · Roadmap · Escalabilidad ·
Equipo · Ask · Cierre.

**Backup / Q&A (12 slides):** divisor + Unit economics · CAC/LTV/MRR · Camino a caja
(EBITDA/runway) · Uso de fondos · SAFE · Valuación · Riesgos · Pipeline B2B ·
Margen por línea · Roadmap técnico · Data room.

## Gráficas interactivas

- **Revenue por año** (2024 → 2027E) con tramo "con inversión" y crecimiento YoY.
- **Mix por línea** (B2C Live / B2B / On-demand AI) apilado y `% B2B + On-demand`.
- **Margen ponderado de contribución** (curva 35% → 47.1%).
- **Embudo Go-To-Market** (comunidad → estudiantes → Live → On-demand → B2B).
- **Uso de fondos US$125K** (donut 60 / 30 / 10).

Todas con tooltips al pasar el cursor y animación de entrada por slide.

## Datos clave

> **Fuente:** `AECODE_Modelo_Financiero_KPIs_B2B2000_Actualizado.xlsx` (modelo
> financiero + KPIs de AECODE). Todas las gráficas del deck se construyen con estos números.

| Año | Revenue | YoY | % B2B + On-demand | Margen pond. | CAC | LTV:CAC | EBITDA |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024 | US$30K | base | 0% | 35.0% | US$38 | 2.8× | −US$13.8K |
| 2025 | US$120K | +300% (×4) | 10.8% | 37.0% | US$19 | 17× | −US$22.0K |
| 2026E | US$220K | +83% | 40% | 42.5% | US$15 | 62× | −US$7.3K |
| 2027E Base | US$370K | +68% | 59.5% | 46.6% | US$11 | 102× | +US$24.1K |
| 2027E Target | US$420K | +91% | 61.9% | 47.1% | — | — | — |

**Unit economics (modelo):** ticket B2C Live US$200 · Microlearning US$40 (susc. US$19/mes) ·
B2B US$2,000 promedio · márgenes por línea **35% / 50% / 60%** (Live / B2B / On-demand) ·
MRR On-demand dic US$1.5K → US$12K · burn US$1.8K → US$175/mes · **EBITDA+ en 2027**.

**Tracción / comunidad:** +95K comunidad · +10K estudiantes · 14 países · +100 alianzas ·
+200 expertos · +12 clientes B2B · 15% ventas internacionales · pipeline B2B 2026 US$55K (28 empresas).

> Unit economics, CAC/LTV, mix, márgenes, EBITDA y pipeline provienen del modelo.
> Los términos de **SAFE y la valuación** son una **propuesta referencial** (a negociar
> en la ronda), etiquetada como tal en los slides.

---

Design system oficial AECODE · generado con Python (single-file, GitHub-Pages ready).
