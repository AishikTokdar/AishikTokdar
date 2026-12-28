<img src="assets/marina.svg" width="100%" alt="Chennai-inspired pixel skyline with a lighthouse, a rooftop cat and the sea at sunset">

<h1>Hey, I’m Aishik Tokdar.</h1>

<p>I’m based in Chennai. I build search tools for research papers and backend systems that process live events. My research looks at how machine learning models handle unfamiliar EEG recordings and changing conditions in wireless networks.</p>

<p>Two projects you can try in the browser are <a href="https://researchpaperrag.pages.dev/">ResearchPaperRAG</a>, which searches six academic databases, and <a href="https://documentrag.pages.dev/">DocumentRAG</a>, which takes you from an answer to the exact page in your PDFs.</p>

<p align="center"><a href="https://www.linkedin.com/in/aishiktokdar/"><img src="assets/link0.svg" width="143" alt="LinkedIn"></a> &nbsp; <a href="https://orcid.org/0009-0007-8509-5721"><img src="assets/link1.svg" width="143" alt="ORCID"></a> &nbsp; <a href="https://researchpaperrag.pages.dev/"><img src="assets/link3.svg" width="143" alt="Paper search"></a> &nbsp; <a href="https://github.com/AishikTokdar/PulseStream"><img src="assets/link2.svg" width="143" alt="PulseStream"></a></p>

<p><img src="assets/numbers.svg" width="100%" alt="Public repos 26, Stars received 20, Contributions 785, Active days 172"></p>

<p><sub>Contribution counts cover the past year. Stars are the total across my public repositories.</sub></p>

<p align="center"><a href="#papers">Papers</a> &nbsp; · &nbsp; <a href="#models">ML &amp; search</a> &nbsp; · &nbsp; <a href="#software">Backend</a> &nbsp; · &nbsp; <a href="#notes">Resources</a> &nbsp; · &nbsp; <a href="#silicon">Chip design</a> &nbsp; · &nbsp; <a href="#devices">Embedded</a> &nbsp; · &nbsp; <a href="#activity">Activity</a></p>

<a name="papers"></a>

<h2><img src="assets/mark4.svg" width="32" align="absmiddle" alt=""> &nbsp;Research and publications</h2>

<p><a href="https://orcid.org/0009-0007-8509-5721">ORCID 0009-0007-8509-5721</a> &nbsp; · &nbsp; Two journal articles and a conference paper in 2026</p>

<h3><a href="https://doi.org/10.1186/s40708-026-00302-4">Detecting mild cognitive impairment from EEG</a></h3>

<p><b>Brain Informatics</b> &nbsp; · &nbsp; Aishik Tokdar, Lakshya Agarwal, Shataghnee Chatterjee and Sukriti</p>

<p>Can a model recognize patterns in brain activity from someone it has never seen? We combined convolutional and recurrent layers to capture short and long patterns in raw EEG. We then used SHAP and LIME to examine what influenced individual predictions. On a separate odor-response EEG dataset, accuracy averaged <b>95.6% across five folds</b>, with different participants in training and testing.</p>

<h3><a href="https://doi.org/10.1109/ACCESS.2026.3755171">Does learning the decomposition help?</a></h3>

<p><b>IEEE Access</b> &nbsp; · &nbsp; Shataghnee Chatterjee, Aishik Tokdar, Animesh Mondal, Sukriti and Patri Upender</p>

<p>Does a dementia classifier work better if it learns how to split an EEG signal into simpler oscillations? We compared fixed and learnable versions of variational mode decomposition. We kept each participant’s recordings together so the model could never see the same person in both training and testing.</p>

<h3><a href="https://doi.org/10.1109/RAEEUCCI67649.2026.11504708">Dynamic spectrum management with deep Q-learning</a></h3>

<p><b>IEEE RAEEUCCI</b> &nbsp; · &nbsp; Aryan Routray, Aishik Tokdar, Abhijay Dhar and Nirmala Paramanandham</p>

<p>What should a radio do when its channel suddenly gets busy? We simulated a radio that learns which channels to use as interference and availability change. A fallback mechanism gives it another channel to switch to. We studied how those choices affect packet delivery and spectrum use.</p>

<a name="models"></a>

<h2><img src="assets/mark2.svg" width="32" align="absmiddle" alt=""> &nbsp;Computer science, machine learning and search</h2>

<p><img src="assets/search.svg" width="100%" alt="DocumentRAG indexes up to five PDFs with FAISS and BM25 and gives page references"></p>

<h3><a href="https://github.com/AishikTokdar/DocumentRAG">DocumentRAG</a></h3>

<p>FAISS · BM25 · Python</p>

<p>When two PDFs describe the same requirement differently, I want to read the passages side by side. DocumentRAG lets me ask one question across up to five files and open the pages behind the answer. Keyword search helps with exact terms, while vector search picks up related wording.</p>

<p><a href="https://documentrag.pages.dev/">Try DocumentRAG ↗</a></p>

<h3><a href="https://github.com/AishikTokdar/ResearchPaperRAG">ResearchPaperRAG</a></h3>

<p>FastAPI · React · Hybrid retrieval</p>

<p>This project starts a step earlier, before I have the papers. It searches arXiv, Crossref, Semantic Scholar, OpenAlex, PubMed and DOAJ. I can add my own PDFs, compare the literature and follow citations from a research gap report back to the sources.</p>

<p><a href="https://researchpaperrag.pages.dev/">Search the literature ↗</a></p>

<p><strong><a href="https://github.com/AishikTokdar/Abstractive-Text-Summarizer">Abstractive summarization</a></strong> &nbsp; I fine-tuned separate BART models on CNN/DailyMail and XSum to compare multi-sentence news summaries with shorter, more compressed ones.</p>

<p><strong><a href="https://github.com/AishikTokdar/Speech-Emotion-Recognition-DL">Speech emotion recognition</a></strong> &nbsp; I compared CNN, LSTM and combined models on speech samples from CREMA-D, RAVDESS, SAVEE and TESS, with feature extraction and audio augmentation.</p>

<p><strong><a href="https://github.com/AishikTokdar/Taxi-Fare-Prediction">Taxi fares in R</a></strong> &nbsp; A statistical look at trip distance, surge pricing and tips, followed by models for estimating fares.</p>

<!-- projects:models -->
<details>
<summary>Machine learning and search · 5 repositories by latest push</summary>

<p><b><a href="https://github.com/AishikTokdar/DocumentRAG">DocumentRAG</a></b> &nbsp; <sub>Last push 23 Dec 2026 UTC</sub><br>Ask questions across up to five PDFs and open the source pages behind each answer. FastAPI combines FAISS vector search with BM25 keyword retrieval and streams responses to a React workspace.<br><sub>bm25 · document-question-answering · faiss · fastapi · hybrid-search · pdf · python · rag · react · retrieval-augmented-generation · semantic-search · server-sent-events · vector-search</sub></p>
<p><b><a href="https://github.com/AishikTokdar/ResearchPaperRAG">ResearchPaperRAG</a></b> &nbsp; <sub>Last push 23 Dec 2026 UTC</sub><br>Search six academic databases, compare papers and inspect the sources behind a research gap report. The FastAPI backend combines keyword and vector retrieval, while the React interface lets readers check citations against PDF passages.<br><sub>academic-search · arxiv · citation-analysis · fastapi · hybrid-search · information-retrieval · literature-review · openalex · pdf · python · rag · react · retrieval-augmented-generation · semantic-search · vector-search · vite</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Abstractive-Text-Summarizer">Abstractive-Text-Summarizer</a></b> &nbsp; <sub>Last push 24 Oct 2025 UTC</sub><br>Fine-tunes two BART models for abstractive news summarization. Compare multi-sentence summaries trained on CNN/DailyMail with the shorter style learned from XSum, and try the published Hugging Face checkpoints.<br><sub>abstractive-summarization · bart · cnn-dailymail · fine-tuning · huggingface · jupyter-notebook · natural-language-processing · nlp · python · sequence-to-sequence · text-summarization · transformers · xsum</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Speech-Emotion-Recognition-DL">Speech-Emotion-Recognition-DL</a></b> &nbsp; <sub>Last push 24 Oct 2025 UTC</sub><br>Compares convolutional, recurrent and combined neural networks for recognizing emotion in speech. Includes feature extraction and audio augmentation across CREMA-D, RAVDESS, SAVEE and TESS recordings.<br><sub>audio-classification · audio-processing · cnn · data-augmentation · deep-learning · feature-extraction · jupyter-notebook · lstm · neural-networks · python · ravdess · speech-emotion-recognition · speech-processing</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Taxi-Fare-Prediction">Taxi-Fare-Prediction</a></b> &nbsp; <sub>Last push 05 Apr 2025 UTC</sub><br>An R study of taxi fares, distance, tips and surge pricing. Includes data cleaning, exploratory plots, hypothesis tests and multiple regression models evaluated with mean absolute error and root mean squared error.<br><sub>data-analysis · data-visualization · exploratory-data-analysis · fare-prediction · hypothesis-testing · machine-learning · multiple-regression · r · regression · statistics · transportation</sub></p>

</details>
<!-- /projects:models -->

<a name="software"></a>

<h2><img src="assets/mark3.svg" width="32" align="absmiddle" alt=""> &nbsp;Backend engineering and applications</h2>

<h3><a href="https://github.com/AishikTokdar/PulseStream">PulseStream</a></h3>

<p>FastAPI · Redis · RabbitMQ · Celery · PostgreSQL</p>

<p>What belongs in the request path? In PulseStream, the API accepts events and checks rate limits in Redis. RabbitMQ queues background work for Celery, and a scheduled task rolls events into hourly totals. A WebSocket connection carries live updates to clients.</p>

<h3><a href="https://github.com/AishikTokdar/RedactMed">RedactMed</a></h3>

<p>AWS Lambda · S3 · SQS · Amazon Bedrock</p>

<p>A batch of clinical notes can take a while to process. I separated uploads from inference so that the browser sends files to S3 and workers pick them up through a queue. The pipeline looks for identifying information and masks it in the output.</p>

<p><strong><a href="https://github.com/AishikTokdar/MediQueue-Connect">MediQueue Connect</a></strong> &nbsp; A hospital queue simulation that uses TCP for appointments and UDP for consultation chat. The browser client connects through WebSockets.</p>

<p><strong><a href="https://github.com/AishikTokdar/HealthCareAppointment_Unthinkable">Healthcare appointments</a></strong> &nbsp; Separate patient, doctor and administrator views cover symptom intake, prescriptions and follow-up summaries. <a href="https://healthcareappointment.pages.dev/">Open the app ↗</a></p>

<p><strong><a href="https://github.com/AishikTokdar/SIH2025-API">Smart Agri API</a></strong> &nbsp; FastAPI serves crop recommendations and yield predictions. The <a href="https://github.com/AishikTokdar/SIH2025-FrontEnd">React dashboard</a> presents recommendations based on soil and weather inputs.</p>

<p><strong><a href="https://github.com/AishikTokdar/Student-Management-App">Student records</a></strong> &nbsp; A small Node.js and Express REST API for creating, updating and retrieving student records in DynamoDB.</p>

<!-- projects:software -->
<details>
<summary>Backend and software · 7 repositories by latest push</summary>

<p><b><a href="https://github.com/AishikTokdar/MediQueue-Connect">MediQueue-Connect</a></b> &nbsp; <sub>Last push 29 Nov 2026 UTC</sub><br>A hospital queue simulator with doctor discovery, appointment booking and live consultations. TCP handles booking requests, UDP carries chat messages and WebSockets connect browser clients to the Python service.<br><sub>appointment-scheduling · argon2id · chat-application · client-server · computer-networks · docker · healthcare · prometheus · pydantic · python · redis · socket-programming · sqlite · tcp · udp · websockets</sub></p>
<p><b><a href="https://github.com/AishikTokdar/RedactMed">RedactMed</a></b> &nbsp; <sub>Last push 29 Nov 2026 UTC</sub><br>Finds and masks identifying details in clinical notes with Amazon Bedrock. Users upload text files or batches to S3, and SQS queues the work for asynchronous processing with AWS Lambda.<br><sub>amazon-bedrock · amazon-s3 · amazon-sqs · aws · aws-lambda · data-redaction · de-identification · document-processing · healthcare · natural-language-processing · pii-detection · privacy · python · serverless · terraform</sub></p>
<p><b><a href="https://github.com/AishikTokdar/PulseStream">PulseStream</a></b> &nbsp; <sub>Last push 19 Nov 2026 UTC</sub><br>A FastAPI service for ingesting events and streaming live updates over WebSockets. Redis limits requests, RabbitMQ and Celery handle background work, and PostgreSQL stores hourly analytics for the dashboard.<br><sub>asyncio · backend · celery · event-driven · event-streaming · fastapi · postgresql · python · rabbitmq · rate-limiting · real-time-analytics · redis · websockets</sub></p>
<p><b><a href="https://github.com/AishikTokdar/HealthCareAppointment_Unthinkable">HealthCareAppointment_Unthinkable</a></b> &nbsp; <sub>Last push 24 Aug 2026 UTC</sub><br>A healthcare appointment and follow-up app with React portals for patients, doctors and administrators. Patients book visits and submit symptoms, while doctors review briefings, manage prescriptions and share visit summaries.<br><sub>appointment-booking · appointment-scheduling · full-stack · healthcare · javascript · medical-records · patient-management · react · vite · web-application</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Student-Management-App">Student-Management-App</a></b> &nbsp; <sub>Last push 23 Oct 2025 UTC</sub><br>A student records app with a Node.js and Express REST API. Create, retrieve, edit and delete records in Amazon DynamoDB, with AWS IAM controlling database access.<br><sub>aws · aws-iam · backend · crud · css · database · dynamodb · express · html · javascript · nodejs · rest-api · student-management · web-application</sub></p>
<p><b><a href="https://github.com/AishikTokdar/SIH2025-API">SIH2025-API</a></b> &nbsp; <sub>Last push 24 Sep 2025 UTC</sub><br>A FastAPI service that estimates crop yield and ranks crops using soil and weather inputs. Includes separate model endpoints, interactive API documentation, health checks and request metrics for the Smart Agri app.<br><sub>agriculture · crop-recommendation · fastapi · machine-learning · model-serving · precision-agriculture · predictive-analytics · python · rest-api · swagger · yield-prediction</sub></p>
<p><b><a href="https://github.com/AishikTokdar/SIH2025-FrontEnd">SIH2025-FrontEnd</a></b> &nbsp; <sub>Last push 24 Sep 2025 UTC</sub><br>A React and Vite interface for Smart Agri. The dashboard organizes crop recommendations and presents agricultural decision tools through reusable JavaScript components styled with Tailwind CSS.<br><sub>agriculture · crop-recommendation · dashboard · frontend · javascript · precision-agriculture · react · tailwindcss · vite · web-application</sub></p>

</details>
<!-- /projects:software -->

<a name="notes"></a>

<h2><img src="assets/mark4.svg" width="32" align="absmiddle" alt=""> &nbsp;Learning resources and web tools</h2>

<p><strong><a href="https://github.com/AishikTokdar/Certification-Guide">Certification guide</a></strong> &nbsp; My collection of AWS and Microsoft exam notes, practice questions and last-minute revision sheets. <a href="https://aishiktokdar.github.io/Certification-Guide/">Read the guide ↗</a></p>

<p><strong><a href="https://github.com/AishikTokdar/forest-nptel">Wildlife ecology quizzes</a></strong> &nbsp; I built a timed quiz app with Next.js to practice NPTEL questions and track scores. <a href="https://forest-nptel.vercel.app">Try a quiz ↗</a></p>

<!-- projects:notes -->
<details>
<summary>Learning resources · 2 repositories by latest push</summary>

<p><b><a href="https://github.com/AishikTokdar/Certification-Guide">Certification-Guide</a></b> &nbsp; <sub>Last push 23 Dec 2026 UTC</sub><br>Study notes for AWS and Microsoft certification exams. Browse exam outlines, practice questions, revision sheets and links to official documentation through a companion website.<br><sub>aws · certification · cloud-computing · exam-preparation · github-pages · javascript · learning-resources · microsoft · practice-questions · study-guide · technical-documentation</sub></p>
<p><b><a href="https://github.com/AishikTokdar/forest-nptel">forest-nptel</a></b> &nbsp; <sub>Last push 06 Apr 2026 UTC</sub><br>Practice NPTEL wildlife ecology questions in timed Next.js quizzes. The app tracks progress and scores during each session and offers a responsive interface with light and dark themes.<br><sub>css · e-learning · ecology · education · nextjs · nptel · quiz · quiz-app · react · responsive-design · tailwindcss · typescript</sub></p>

</details>
<!-- /projects:notes -->

<a name="silicon"></a>

<h2><img src="assets/mark0.svg" width="32" align="absmiddle" alt=""> &nbsp;ECE · Chip design and inference</h2>

<p><img src="assets/silicon.svg" width="100%" alt="PicoRV32 workflow from RTL through synthesis, routing and verification"></p>

<h3><a href="https://github.com/AishikTokdar/RISC-V-Core-Physical-Design">Taking PicoRV32 from RTL to GDSII</a></h3>

<p>RISC-V · SKY130 · Genus · Innovus · Tempus</p>

<p>I took a 32-bit RISC-V core through synthesis, equivalence checking, placement and routing at a <b>100 MHz target</b>. Genus reported 6,459 standard cells. After routing, the Tempus setup report showed <b>+0.088 ns of slack</b>. The physical checks reported zero DRC violations and a passing LVS comparison.</p>

<p><a href="https://github.com/AishikTokdar/RISC-V-Core-Physical-Design/blob/main/6.Tempus/setup.rpt">Inspect the timing report</a> &nbsp; · &nbsp; <a href="https://github.com/AishikTokdar/RISC-V-Core-Physical-Design/tree/main/7.GDSII_Export">Browse the layout export</a></p>

<h3><a href="https://github.com/AishikTokdar/12T-Schmitt-Trigger-SRAM">A 4 Kb SRAM built around a Schmitt trigger</a></h3>

<p>Cadence Virtuoso · 90 nm CMOS · 12T SRAM</p>

<p>I started with a 12-transistor bit cell and organized the memory into <b>512 words of 8 bits</b>. The interesting part is how the cell behaves while it holds, reads and writes a bit. I collected the schematics, physical layout images and simulation plots in a browser dashboard.</p>

<p><a href="https://aishiktokdar.github.io/12T-Schmitt-Trigger-SRAM/">Explore the memory design ↗</a></p>

<h3><a href="https://github.com/AishikTokdar/NeuroSomno-HDL">NeuroSomno-HDL</a></h3>

<p>Verilog · Q3.13 · EEG</p>

<p>For this experimental sleep apnea classifier, I converted the network weights to signed 16-bit values. A final class label can hide arithmetic errors, so I checked the individual neuron outputs against an integer reference. Across 30 frames, <b>all 2,160 comparisons matched</b>. That checks RTL arithmetic. Board testing and evaluation on annotated patient data remain open.</p>

<p><a href="https://aishiktokdar.github.io/NeuroSomno-HDL/">View the verification results ↗</a></p>

<h3><a href="https://github.com/AishikTokdar/NeuroForge-HLS">NeuroForge-HLS</a></h3>

<p>C++ · PyTorch · CIFAR-10 · HLS</p>

<p>I ported ReducedVGG to C++ and checked every prediction on the CIFAR-10 test split. The host implementation matched the Python model on <b>10,000 out of 10,000 images</b>. Both got 87.26% of the labels right. Agreement measures the port, while accuracy measures the classifier. FPGA synthesis and board measurements are still pending.</p>

<p><a href="https://aishiktokdar.github.io/NeuroForge-HLS/">Compare the model outputs ↗</a></p>

<!-- projects:silicon -->
<details>
<summary>Chip design · 4 repositories by latest push</summary>

<p><b><a href="https://github.com/AishikTokdar/12T-Schmitt-Trigger-SRAM">12T-Schmitt-Trigger-SRAM</a></b> &nbsp; <sub>Last push 30 Nov 2026 UTC</sub><br>A 4 Kb SRAM in GPDK 90 nm CMOS, built from 12-transistor Schmitt-trigger cells arranged as 512 words of 8 bits. Explore the Cadence Virtuoso schematics, layout images and noise-margin simulations in a browser.<br><sub>analog-design · cadence-virtuoso · circuit-simulation · cmos · integrated-circuits · memory-array · memory-design · python · schmitt-trigger · sram · static-noise-margin · transistor-level · vlsi</sub></p>
<p><b><a href="https://github.com/AishikTokdar/RISC-V-Core-Physical-Design">RISC-V-Core-Physical-Design</a></b> &nbsp; <sub>Last push 30 Nov 2026 UTC</sub><br>PicoRV32 physical design on SKY130 with a 100 MHz clock target. Follow the 32-bit RISC-V core through synthesis, equivalence checks, placement and routing, then inspect timing reports, DRC and LVS results and the exported GDSII.<br><sub>asic · cadence · design-rule-checking · gdsii · genus · innovus · logic-synthesis · physical-design · picorv32 · place-and-route · risc-v · rtl · rtl-to-gdsii · sky130 · static-timing-analysis · verilog · vlsi</sub></p>
<p><b><a href="https://github.com/AishikTokdar/NeuroForge-HLS">NeuroForge-HLS</a></b> &nbsp; <sub>Last push 29 Nov 2026 UTC</sub><br>Ports ReducedVGG from PyTorch to C++ for high-level synthesis. The host simulation matches all 10,000 PyTorch predictions on CIFAR-10, with 87.26% test accuracy. Includes training, weight export and comparison tools.<br><sub>cifar-10 · classification · cnn · computer-vision · cpp · fixed-point · fpga · hardware-acceleration · high-level-synthesis · image-classification · inference · neural-network · python · pytorch · quantization · rtl</sub></p>
<p><b><a href="https://github.com/AishikTokdar/NeuroSomno-HDL">NeuroSomno-HDL</a></b> &nbsp; <sub>Last push 29 Nov 2026 UTC</sub><br>Experimental EEG classifier for sleep apnea with signed 16-bit fixed-point inference in Verilog. The testbench checks neuron outputs against an integer reference across 30 frames, covering 2,160 comparisons.<br><sub>classification · digital-design · eeg · fixed-point · fpga · hardware-acceleration · matlab · neural-network · python · pytorch · quantization · regression · rtl · rtl-simulation · sleep-apnea · verification · verilog</sub></p>

</details>
<!-- /projects:silicon -->

<a name="devices"></a>

<h2><img src="assets/mark1.svg" width="32" align="absmiddle" alt=""> &nbsp;ECE · Embedded systems and signals</h2>

<p><img src="assets/edge.svg" width="100%" alt="Four motor sensor signals feed an ESP32 decision tree and offline alerts"></p>

<h3><a href="https://github.com/AishikTokdar/Real-Time-Motor-Health-Monitoring-and-Predictive-Fault-Detection">A motor monitor that works without Wi-Fi</a></h3>

<p>ESP32 · C++ · TinyML · Blynk</p>

<p>On the bench, I use vibration, temperature, current and shaft speed to classify five motor states. The ESP32 extracts features and runs the decision tree locally. If the network disconnects, the dashboard loses updates but the device keeps sensing and raising alerts.</p>

<h3><a href="https://github.com/AishikTokdar/Dual-Axis-Solar-Tracking-and-Real-Time-Energy-Performance-Monitoring">Tracking the sun with two microcontrollers</a></h3>

<p>STM32 · ESP32 · INA226 · Embedded C</p>

<p>Four light sensors tell the STM32 which way to turn the panel. A separate ESP32 measures voltage and current, accumulates energy readings and serves a local dashboard. Splitting the jobs lets me inspect the electrical output independently of the pan and tilt controls.</p>

<p><a href="https://aishiktokdar.github.io/Dual-Axis-Solar-Tracking-and-Real-Time-Energy-Performance-Monitoring/">See the circuit and measurements ↗</a></p>

<p><strong><a href="https://github.com/AishikTokdar/Audio-Signal-Processing-and-Filtering-using-MATLAB">Audio filtering in MATLAB</a></strong> &nbsp; I added noise to audio samples and compared six filters. A narrow notch and a wide band-stop filter make an especially useful pair for hearing how much of the original signal gets removed.</p>

<p><strong><a href="https://github.com/AishikTokdar/Hybrid-Quantum-Optical-Key-Generation">Optical communications</a></strong> &nbsp; A Python simulation project covering BB84 and optical physical-layer key generation over fiber channels.</p>

<!-- projects:devices -->
<details>
<summary>Embedded systems and signals · 4 repositories by latest push</summary>

<p><b><a href="https://github.com/AishikTokdar/Dual-Axis-Solar-Tracking-and-Real-Time-Energy-Performance-Monitoring">Dual-Axis-Solar-Tracking-and-Real-Time-Energy-Performance-Monitoring</a></b> &nbsp; <sub>Last push 30 Nov 2026 UTC</sub><br>A dual-axis solar tracker with separate control and measurement boards. An STM32 follows four light sensors while an ESP32 reads voltage and current from an INA226 and charts energy output on a local dashboard.<br><sub>c · css · data-acquisition · embedded-c · embedded-systems · energy-monitoring · esp32 · html · ina226 · iot · javascript · matlab · microcontrollers · pid-control · python · servo-control · solar-energy · solar-tracker · stm32</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Real-Time-Motor-Health-Monitoring-and-Predictive-Fault-Detection">Real-Time-Motor-Health-Monitoring-and-Predictive-Fault-Detection</a></b> &nbsp; <sub>Last push 30 Nov 2026 UTC</sub><br>An ESP32 bench prototype that classifies five motor states from vibration, current, temperature and shaft speed. An on-device decision tree drives local alerts even when the Blynk dashboard is offline.<br><sub>arduino · blynk · condition-monitoring · cpp · decision-tree · edge-ai · embedded-systems · esp32 · fault-detection · iot · predictive-maintenance · python · sensor-fusion · tinyml · vibration-analysis</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Hybrid-Quantum-Optical-Key-Generation">Hybrid-Quantum-Optical-Key-Generation</a></b> &nbsp; <sub>Last push 29 Sep 2026 UTC</sub><br>Simulates two approaches to key generation over optical fiber. The Python project pairs a Qiskit model of decoy-state BB84 with an optical physical-layer simulation for studying the combined system.<br><sub>bb84 · optical-communications · optical-fiber · physical-layer · python · qiskit · quantum-communication · quantum-computing · quantum-key-distribution · simulation</sub></p>
<p><b><a href="https://github.com/AishikTokdar/Audio-Signal-Processing-and-Filtering-using-MATLAB">Audio-Signal-Processing-and-Filtering-using-MATLAB</a></b> &nbsp; <sub>Last push 17 Nov 2024 UTC</sub><br>MATLAB experiments with synthesized signals and noisy audio recordings. Compare low-pass, high-pass, band-pass, band-stop, peak and notch filters to hear how each changes the original recording.<br><sub>audio-filtering · audio-processing · bandpass-filter · digital-filters · dsp · frequency-response · low-pass-filter · matlab · noise-reduction · notch-filter · signal-processing · signals-and-systems</sub></p>

</details>
<!-- /projects:devices -->

<a name="activity"></a>

<h2><img src="assets/mark5.svg" width="32" align="absmiddle" alt=""> &nbsp;Tools and GitHub activity</h2>

<p align="center"><a href="https://github.com/tandpfun/skill-icons"><img width="446" src="https://skillicons.dev/icons?i=py,cpp,c,matlab,r,js,ts,react,fastapi,redis,aws,docker,git,terraform&amp;perline=7" alt="Python, C++, C, MATLAB, R, JavaScript, TypeScript, React, FastAPI, Redis, AWS, Docker, Git and Terraform"></a></p>

<p>For hardware projects I also use <b>Verilog, Cadence Virtuoso, Genus, Innovus and Tempus</b>. GitHub often lists Python first because the training and verification code lives alongside the RTL.</p>

<p><img src="assets/languages.svg" width="100%" alt="Python 11, JavaScript 4, Jupyter Notebook 4, Other 6, Unclassified 1"></p>

<p><img src="assets/activity.svg" width="100%" alt="Weekly contributions, 28 Dec 2025 – 28 Dec 2026. Peak of 52 contributions."></p>

<p><sub>Each bar represents a week. Orange marks the busiest week, and the last bar includes the current week so far.</sub></p>

<hr>

<p align="center"><b>Thanks for stopping by.</b><br><a href="https://www.linkedin.com/in/aishiktokdar/">Find me on LinkedIn</a> &nbsp; · &nbsp; <a href="https://github.com/AishikTokdar?tab=repositories">Browse all repositories</a></p>
