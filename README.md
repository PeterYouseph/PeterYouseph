<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/terminal-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/terminal-light.svg">
    <img alt="José Pedro Cândido Lopes Peres (PeterYouseph) — Terminal Profile" src="./assets/terminal-dark.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/joselp"><code>[ ↗ linkedin/in/joselp ]</code></a>
  &nbsp;·&nbsp;
  <a href="mailto:peteryouseph@gmail.com"><code>[ ✉ peteryouseph@gmail.com ]</code></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/PeterYouseph?tab=repositories"><code>[ ⌘ repositories ]</code></a>
</p>

---

### `❯ whoami`

Computer Engineer (**UFMS**), **M.Sc. candidate in Computer Science** focusing on AI, Machine Learning, and healthcare applications, and **MBA in Data Analytics** candidate (**USP/ESALQ**). Currently working as a **Software Engineer at LEDES** (SIGFAP) and **Scientific Researcher** in Biomedical Engineering (**UFMS × UnB**), co-author of **INPI-registered sEMG biomedical software** and active in **CBSoft** software engineering research — bridging **AI Forward Deployed Engineering**, **Data Science / ML**, and **production Software Engineering**.

---

### `❯ ls -la ~/projects --featured --by-lens`

#### 1 · AI & Forward Deployed Engineering (Agents · MCP · GenAI · Observability)

| Project | Stack | Key Metrics & Architecture | Demo / Docs |
| :--- | :--- | :--- | :--- |
| [**`evidence-gate`**](https://github.com/PeterYouseph/evidence-gate) | `Python` `FastAPI` `React` `TypeScript` `MCP` `pgvector` `Terraform` | Medical Device & AI Regulatory Compliance Copilot (FDA 510(k)/SaMD/PCCP, EU MDR/AI Act, NIST AI RMF) with hybrid Dense+BM25 RRF retrieval, deterministic citation verifier (**1.00 faithfulness**, **1.00 abstention**, **0.98 context recall** across **64 gold/adversarial evals**), PII/injection guardrails, HITL gap-to-eval triage, **93.8% test coverage**, and Terraform AWS IaC. | [Live App](https://evidence-gate-psi.vercel.app/) · [API Docs](https://evidence-gate-api.onrender.com/docs) · [Case Study](https://github.com/PeterYouseph/evidence-gate/blob/main/docs/case-study.md) |
| [**`emg_export`**](https://github.com/PeterYouseph/emg_export) | `Python` `MCP` `FastAPI` `OTel` `SciPy` `Parquet` `Docker` | Agent-ready `.edf` sEMG QC/DSP toolkit with built-in waveform/FFT Web Playground, MCP JSON-RPC 2.0 server, hardened FastAPI gateway, OpenTelemetry spans, **8/8 (100%) deterministic MCP safety evals**, Zstd Parquet & multi-core cohort batching. | [Live Playground](https://emg-export-agent-api.onrender.com/) · [Docs](https://peteryouseph.github.io/emg_export/) · [PyPI](https://pypi.org/project/emg-export/) |
| [**`EmotePet-API`**](https://github.com/PeterYouseph/EmotePet-API) | `FastAPI` `AWS Rekognition` `Bedrock` `Docker` | Multimodal AI API for emotion & pet breed detection with multi-model Bedrock routing (Nova/Claude/Llama), parallel AWS fan-out, and LRU+TTL caching. | `Docker / Swagger` |
| [**`AWS-Chatbot-TTS`**](https://github.com/PeterYouseph/AWS-Chatbot-TTS) | `Python` `Amazon Polly` `Lex` `S3` | Serverless Text-to-Speech & conversational AI pipeline converting text to audio via Amazon Polly and publishing artifacts to S3. | `Serverless / AWS` |

#### 2 · Data Science & Machine Learning (Forecasting · Serving · Drift Telemetry)

| Project | Stack | Key Metrics & Architecture | Demo / Docs |
| :--- | :--- | :--- | :--- |
| [**`AWS-Hotel-Classification-Inference`**](https://github.com/PeterYouseph/AWS-Hotel-Classification-Inference) | `Python` `XGBoost` `FastAPI` `SageMaker` `Docker` | Hotel price-tier ML pipeline achieving **83.1% Kaggle accuracy** and **31k rec/s** vectorized batch serving across local/S3/SageMaker backends with background audit and `/metrics` drift telemetry. | `Docker / FastAPI` |
| [**`nautical-analytics-dashboard`**](https://github.com/PeterYouseph/nautical-analytics-dashboard) | `Python` `scikit-learn` `Parquet` `Streamlit` `Docker` | Commercial BI & ML suite with multi-model demand forecasting (**-36% MAE** vs. naive baseline), sparse CSR top-K recommender (**10× fewer graph edges**), and selective Parquet ETL. | `Streamlit / Docker` |

> *In progress (Flagship #2): `MyoCausal-ML` — Clinical sEMG PyTorch/ONNX deep learning + CUPED/DoWhy/EconML causal rehabilitation platform (live demo URL slot reserved).*

#### 3 · Systems & Software Engineering (Cross-Platform Tooling · Compilers · Low-Level)

| Project | Stack | Key Metrics & Architecture | Demo / Docs |
| :--- | :--- | :--- | :--- |
| [**`spotdeck`**](https://github.com/PeterYouseph/spotdeck) | `Python` `TUI` `SQLite` `SSE` `OAuth PKCE` | Zero-infrastructure cross-platform terminal music cockpit (**Linux, WSL2, macOS, Windows**) supporting **8 music services** (Spotify, Audius, Radio Browser, Local, Archive, YouTube, Subsonic, Jellyfin), adaptive per-service UX, embedded SSE Web Speaker, and local SQLite Wrapped analytics. | `spotdeck --demo` |
| [**`TP_Compiladores`**](https://github.com/PeterYouseph/TP_Compiladores) | `C++` | Complete compiler implementation for the `"C--"` language covering lexical analysis, syntax parsing, AST construction, semantic validation, and code generation. | `CLI / Source` |

> *In progress (Flagship #3): `StreamGuard` — Event-driven ingestion, transactional outbox/DLQ, DuckDB/dbt lakehouse & k6/OTel SRE suite (live demo URL slot reserved).*

---

### `❯ cat ~/.config/stack.toml`

```toml
[languages]
primary   = ["Python", "TypeScript", "JavaScript", "C", "C++"]
secondary = ["Dart", "Java", "R", "VHDL", "SQL"]

[ai_fde_and_ml]
agents    = ["MCP (JSON-RPC 2.0)", "OpenAI/Gemini Function Calling", "Deterministic Evals", "OpenTelemetry"]
ai_ml     = ["Deep Learning (CNNs)", "Biomedical sEMG DSP", "XGBoost / scikit-learn", "Prompt Engineering"]
analytics = ["Data Analysis", "Statistical Modeling", "Parquet / SQLite", "Business Intelligence"]
aws       = ["SageMaker", "Bedrock", "Rekognition", "Polly", "Lex", "Comprehend", "S3", "CloudWatch"]

[software_engineering]
backend   = ["FastAPI", "REST / SSE APIs", "System Integrations", "Docker", "GitHub Actions CI/CD"]
frontend  = ["React", "Next.js", "Flutter", "Tailwind CSS", "MUI", "UX/UI & Figma"]
```

---

### `❯ ./explore.sh` &nbsp;*(click any command to expand)*

<details>
<summary><code>$ git log --graph --experience</code> — Professional &amp; Research Timeline</summary>

<br>

```text
* 2024-04 .. present  Software Engineer @ LEDES (UFMS)
│                     SIGFAP project: UX/UI design, requirements analysis & validation,
│                     workflow refinement, bug fixing, and usability testing.
│
* 2023-04 .. present  Scientific Researcher @ UFMS × UnB
│                     Electronics & Communication group — Biomedical Engineering,
│                     INPI-registered sEMG software, electrical/EMG signal processing,
│                     CNNs, and physical/occupational therapy effectiveness analysis.
│
* 2025-09 .. 2026-03  Software Engineer / Full-Stack & Automation Engineer @ Keros
│                     Built web applications, REST APIs, databases, system integrations,
│                     and AI-driven workflow automations for operational efficiency.
│
* 2024-03 .. 2024-08  AI & ML with AWS Intern @ Compass.UOL
│                     Compass.UOL Academy: AWS Cloud, ML & Generative AI with SageMaker,
│                     Bedrock, Rekognition, Polly, Lex, Comprehend, Kendra, Transcribe.
│
* 2023-03 .. 2024-04  Mobile Developer & UX/UI Designer @ LEDES (PIBITI/CNPq)
* 2022-09 .. 2023-04  Web Developer & UX/UI Designer @ LEDES (FUNDECT)
* 2021-01 .. 2023-01  Sales & Marketing Director / Mobile UI/UX Dev (Flutter) @ Mega Júnior UFMS
```

</details>

<details>
<summary><code>$ cat ~/education_and_certs.md</code> — Academic Background, IP &amp; Certifications</summary>

<br>

**Education**
- **M.Sc. in Computer Science** — *Federal University of Mato Grosso do Sul (UFMS)* · `Aug 2026 – Present`
  - Focus: Artificial Intelligence, Machine Learning, healthcare applications, biomedical signal processing, and deep learning.
- **MBA in Data Analytics** — *USP / ESALQ* · `In progress`
  - Focus: Data analysis, statistical methods, data visualization, and business intelligence.
- **B.Sc. in Computer Engineering** — *Federal University of Mato Grosso do Sul (UFMS)* · `Mar 2020 – Jul 2025`

**Research, Software IP & Achievements**
- **INPI-Registered sEMG Biomedical Software** — *UFMS × UnB Biomedical Engineering Research Group*
- **CBSoft (Brazilian Conference on Software)** — *Academic & software engineering research community involvement*
- **AWS Certified Cloud Practitioner** — *Amazon Web Services* (`Aug 2024 – Aug 2027`)
- **AI-Assisted Certified Professional** — *Compass.UOL* (`Jul 2024`)
- **22nd Brazilian Olympiad in Informatics (OBI 2020)** — Senior Level Competitor
- **English Course – Learn English** — *British Council* (`354 hours`)

</details>

<details>
<summary><code>$ cat ~/research/biomed.txt</code> — Biomedical Engineering, IP &amp; AI Research</summary>

<br>

```text
GROUP   : Electronics and Communication Research Group (UFMS × UnB)
DOMAIN  : Biomedical Engineering · Electromedicine · Healthcare AI
IP/CONF : INPI-registered sEMG software · CBSoft research involvement
TOPICS  : • Electrical / sEMG biomedical signal acquisition, QC & DSP
          • Deep Learning & Convolutional Neural Networks (CNNs)
          • Electronic systems analysis & instrumentation
          • Effectiveness analysis in physical & occupational therapy
TOOLING : Python · R · Jupyter · .edf/.csv/.parquet pipelines (see: emg_export)
```

</details>

<details>
<summary><code>$ ls ~/projects --more</code> — Additional Public Repositories</summary>

<br>

| Repository | Stack | Description |
| :--- | :--- | :--- |
| [**`myfuse-SO`**](https://github.com/PeterYouseph/myfuse-SO) | `C` | User-space filesystem built with the FUSE interface. |
| [**`Alarm-System-MCU-F040`**](https://github.com/PeterYouseph/Alarm-System-MCU-F040) | `C` | Embedded alarm system firmware for the F040 microcontroller. |
| [**`labHardware-TP`**](https://github.com/PeterYouseph/labHardware-TP) | `VHDL` | Hardware modeling of a System-on-a-Chip (SoC). |
| [**`jera-desafio-tecnico-devweb`**](https://github.com/PeterYouseph/jera-desafio-tecnico-devweb) | `TypeScript` `Next.js` `MUI` | Pomodoro Timer web application built with React, Next.js, and MUI. |
| [**`This-day-in-Space-Compass`**](https://github.com/PeterYouseph/This-day-in-Space-Compass) | `JavaScript` `Docker` | Web app exploring historical space events by date or range. |
| [**`article_to_audio`**](https://github.com/PeterYouseph/article_to_audio) | `Python` `Jupyter` | Utility converting `.pdf` articles into `.mp3` audio. |

</details>

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg">
    <img alt="Terminal status bar" src="./assets/footer-dark.svg" width="100%">
  </picture>
</p>
