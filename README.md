<img src="assets/marina.svg" width="100%" alt="Chennai-inspired pixel skyline with a lighthouse, a rooftop cat and the sea at sunset">

<h1>Hey, I’m Aishik Tokdar.</h1>

<p>I’m based in Chennai. I design digital circuits, build embedded systems and write software for searching research papers. The smallest thing here is a <b>12-transistor memory cell</b>. My literature search tool queries <b>six academic databases</b> at once.</p>

<p><b>Can two models agree on every image and still get 1,274 of them wrong?</b> That happened when I ported a neural network from Python to C++. The port matched perfectly, right down to the mistakes. I wrote up the test in <a href="https://github.com/AishikTokdar/NeuroForge-HLS">NeuroForge-HLS</a>.</p>

<p align="center"><a href="https://www.linkedin.com/in/aishiktokdar/"><img src="assets/link0.svg" width="143" alt="LinkedIn"></a> &nbsp; <a href="https://aishiktokdar.github.io/12T-Schmitt-Trigger-SRAM/"><img src="assets/link1.svg" width="143" alt="SRAM viewer"></a> &nbsp; <a href="https://aishiktokdar.github.io/Dual-Axis-Solar-Tracking-and-Real-Time-Energy-Performance-Monitoring/"><img src="assets/link2.svg" width="143" alt="Solar tracker"></a> &nbsp; <a href="https://researchpaperrag.pages.dev/"><img src="assets/link3.svg" width="143" alt="Paper search"></a></p>

<p><img src="assets/numbers.svg" width="100%" alt="Public repos 26, Stars received 20, Contributions 782, Active days 172"></p>

<p><sub>Contribution counts cover the past year. Stars are the total across my public repositories.</sub></p>

<p align="center"><a href="#silicon">Chip design</a> &nbsp; · &nbsp; <a href="#devices">Embedded</a> &nbsp; · &nbsp; <a href="#models">ML &amp; search</a> &nbsp; · &nbsp; <a href="#software">Software</a> &nbsp; · &nbsp; <a href="#notes">Study notes</a> &nbsp; · &nbsp; <a href="#activity">Activity</a></p>

<a name="silicon"></a>

<h2><img src="assets/mark0.svg" width="32" align="absmiddle" alt=""> &nbsp;Chip design and inference</h2>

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

<a name="devices"></a>

<h2><img src="assets/mark1.svg" width="32" align="absmiddle" alt=""> &nbsp;Embedded systems and signals</h2>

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

<a name="models"></a>

<h2><img src="assets/mark2.svg" width="32" align="absmiddle" alt=""> &nbsp;Machine learning and document search</h2>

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

<a name="software"></a>

<h2><img src="assets/mark3.svg" width="32" align="absmiddle" alt=""> &nbsp;Backends and applications</h2>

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

<a name="notes"></a>

<h2><img src="assets/mark4.svg" width="32" align="absmiddle" alt=""> &nbsp;Study notes and experiments</h2>

<p><strong><a href="https://github.com/AishikTokdar/Certification-Guide">Certification guide</a></strong> &nbsp; My collection of AWS and Microsoft exam notes, practice questions and last-minute revision sheets. <a href="https://aishiktokdar.github.io/Certification-Guide/">Read the guide ↗</a></p>

<p><strong><a href="https://github.com/AishikTokdar/forest-nptel">Wildlife ecology quizzes</a></strong> &nbsp; I built a timed quiz app with Next.js to practice NPTEL questions and track scores. <a href="https://forest-nptel.vercel.app">Try a quiz ↗</a></p>

<p><strong><a href="https://github.com/AishikTokdar/British-Airways-Forage-Virtual-Internship">British Airways on Forage</a></strong> &nbsp; Two data science exercises with notebooks and slide decks, one on passenger reviews and the other on booking behavior.</p>

<p><strong><a href="https://github.com/AishikTokdar/IITG-ai-Summer-Course-2023">IIT Guwahati summer course</a></strong> &nbsp; Machine learning coursework, weekly assignments and hackathon materials from the 2023 program.</p>

<a name="activity"></a>

<h2><img src="assets/mark5.svg" width="32" align="absmiddle" alt=""> &nbsp;Tools and GitHub activity</h2>

<p align="center"><a href="https://github.com/tandpfun/skill-icons"><img width="446" src="https://skillicons.dev/icons?i=py,cpp,c,matlab,r,js,ts,react,fastapi,redis,aws,docker,git,terraform&amp;perline=7" alt="Python, C++, C, MATLAB, R, JavaScript, TypeScript, React, FastAPI, Redis, AWS, Docker, Git and Terraform"></a></p>

<p>For hardware projects I also use <b>Verilog, Cadence Virtuoso, Genus, Innovus and Tempus</b>. GitHub often lists Python first because the training and verification code lives alongside the RTL.</p>

<p><img src="assets/languages.svg" width="100%" alt="Python 10, JavaScript 4, Jupyter Notebook 4, Other 6, Unclassified 2"></p>

<p><img src="assets/activity.svg" width="100%" alt="Weekly contributions, 28 Dec 2025 – 28 Dec 2026. Peak of 52 contributions."></p>

<p><sub>Each bar represents a week. Orange marks the busiest week, and the last bar includes the current week so far.</sub></p>

<hr>

<p align="center"><b>Thanks for stopping by.</b><br><a href="https://www.linkedin.com/in/aishiktokdar/">Find me on LinkedIn</a> &nbsp; · &nbsp; <a href="https://github.com/AishikTokdar?tab=repositories">Browse all repositories</a></p>
