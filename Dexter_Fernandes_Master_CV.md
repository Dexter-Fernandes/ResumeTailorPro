# Dexter Fernandes -- Master CV

Bristol, UK | +44 7436 007369 | dexterfernandes11@gmail.com | linkedin.com/in/dexterferns | github.com/Dexter-Fernandes

**How to use this file:** the single source of truth for every track (CV, Robotics, LLM, SLAM, Software, PLC). Every bullet below is deduplicated, under 200 characters, and drop-in ready. To tailor, pick bullets from the tagged groups rather than rewriting. Nothing here needs shortening.

**Title line, pick one to match the job:** Computer Vision Engineer, Machine Learning Engineer, Robotics Software Engineer, Software Engineer, Backend Software Engineer

---

## SUMMARY VARIANTS (pick one, all under 450 characters)

**A. Production / edge CV (default)**
Computer Vision Engineer with 3+ years building and deploying real-time vision systems on edge hardware. Owned production pipelines end to end on NVIDIA DeepStream and OpenVINO for oil and gas and construction safety clients, from data curation and training through quantisation, deployment and on-site validation. MSc Robotics (Merit), University of Bristol.

**B. Robotics / perception**
Robotics and perception engineer with an MSc in Robotics (Merit) and 3+ years of commercial computer vision experience. Built LiDAR SLAM with real-time radiation mapping in ROS on a Clearpath Husky, and shipped real-time multi-camera perception to industrial sites. Comfortable across sensor calibration, point cloud processing and deterministic real-time inference.

**C. ML engineering / applied science**
Machine learning engineer with 3+ years delivering computer vision models into 24/7 production. Work spans detector training and adaptation in PyTorch, quantisation and pruning for edge targets, multivariate time-series classification over 91 sensor channels, and the experiment tracking and benchmarking that supports model selection. MSc Robotics (Merit).

**D. Generalist software engineer**
Software engineer with 3+ years building and operating production systems, from C++17 edge inference to containerised Python services on Azure. Comfortable owning a service end to end: design, tests, deployment, monitoring, and the 2am failure. MSc Robotics, University of Bristol. Based in Bristol.

**E. Backend and platform**
Backend engineer with 3+ years shipping Python and C++ services in production. Built containerised inference microservices on Azure with queue-based async processing, owned the PostgreSQL schema behind operational reporting, and cut live pipeline crashes by 67% through health checks, retries and structured observability. MSc Robotics, University of Bristol.

---

## RELEVANT EXPERIENCE

### Esbaar -- AI Engineer (01/2023 - 08/2023, Muscat, Oman)

**Deployment and reliability**
- Developed and maintained NVIDIA DeepStream 6.x and FFmpeg video pipelines for 24/7 perception on BP drilling rigs, covering camera ingestion, inference and field diagnostics in desert conditions.
- Hardened deployed services with Dockerised microservices, Kafka messaging, health checks and safe restarts, cutting live video pipeline crashes by 67% and enabling recovery without site visits.
- Built a watchdog application that detected and restarted failed services on edge devices, removing the need for site visits to recover pipelines.
- Designed and wrote the watchdog's REST API, exposing service health and restart control so operators and other services could act on failures remotely.
- Used multiprocessing to isolate capture from inference on shared edge hardware, keeping one stalled stream from blocking the rest of the pipeline.
- Added observability with structured logs, metrics, timeouts, retries and message validation, cutting root-cause analysis time on live deployments.
- Developed Python inference services test-first, writing tests before implementation and running them locally and through GitHub Actions to verify behaviour before release.
- Used pytest, unittest and linting in CI for edge inference modules to check changes before deployment.

**Modelling and optimisation**
- Owned the end-to-end ML lifecycle for real-time perception on BP rigs, from data curation and training through deployment and on-site validation, improving F1 by 15% under 24/7 operation.
- Designed adversarial-condition training experiments (occlusion, lighting variation, motion artefacts), benchmarking robustness on F1 and failure rate to reach a 15% F1 gain in 3 months.
- Fine-tuned pre-trained YOLOv5 detectors in PyTorch, replacing backbone and neck layers and retraining for rig-specific classes, with Optuna sweeps and Weights & Biases tracking across runs.
- Benchmarked YOLOv5 against EfficientDet on a repeatable harness, quantifying accuracy, latency and stability pre and post optimisation to catch regressions before release.
- Ran TIDE error analysis on COCO-format production data to split live detector failures by error type, directing dataset fixes and threshold tuning at the dominant one.
- Defined a repeatable baseline to FP16 to validation workflow with acceptance thresholds, giving consistent latency, memory and stability outcomes across deployments.
- Applied image preprocessing and artefact detection with OpenCV and scikit-image to catch mud and sand contamination on camera feeds, reducing false positives by 13%.
- Generated synthetic images and augmentation routines with OpenCV and scikit-image to cover edge cases in harsh industrial conditions, improving robustness on contaminated feeds.
- Debugged training dynamics and convergence, balancing model complexity, augmentation and validation strategy to improve generalisation under lighting variation, occlusion and motion blur.
- Applied Bayesian optimisation, ablation studies, hypothesis testing and confidence intervals in Jupyter to support model selection, threshold tuning and failure analysis.
- Built Matplotlib charts in Jupyter of training curves, confusion matrices, per-class metrics, production drift and activity classification results for model selection and leadership reviews.

**Data and pipelines**
- Built ingestion and validation pipelines across image, video and sensor data with Airflow, MLflow, DVC and CVAT, processing 3.6 million records and cutting rollout from 72h to under 24h.
- Built an activity classification workstream over 91 sensor channels using MultiRocket, gradient boosting and random forests for multivariate time-series classification.

**Field validation and communication**
- Led on-site validation on BP rig deployments, diagnosing model failures under lighting, motion and environmental stressors and turning findings into fixes for live operation.
- Owned post-deployment monitoring and drift tracking for fielded vision systems, catching regressions early and feeding failure analysis back into retraining.
- Built an internal Django dashboard (views, templates, forms; JavaScript and responsive Bootstrap front end) letting operators inspect live feeds, inference results, system health and performance metrics without an engineer, cutting debugging time on deployed systems.
- Documented failure modes, recovery procedures and deployment guardrails for engineers supporting fielded systems.
- Presented performance findings to leadership, project managers and rig operators, turning production signals into rollout and optimisation decisions.
- Ran formal peer code reviews and QA activities inside each Agile sprint, improving maintainability and reducing defects.

### LivNSense Technologies -- Lead Software Engineer, AI (05/2020 - 12/2022, Bengaluru, India)

**Leadership and ownership**
- Led four engineers delivering a two-stage detection and helmet-colour classification system for construction safety in Texas, cutting false positives by 33% within latency and power budgets.
- A/B tested a two-stage helmet detection system against the previous model for three weeks on construction vehicle cameras, where a SciPy chi-squared test on manually reviewed alerts showed a statistically significant 33% drop in false positives, all within latency and power budgets.
- Coordinated task allocation, code reviews, releases and production support for the four-engineer team.
- Set experimentation standards, reviewed model performance and mentored junior engineers, guiding optimisation strategy for production deployments.
- Owned production ML pipelines end to end, from ingestion and labelling through training, optimisation, deployment, monitoring and field validation for industrial safety systems.

**C++ and edge inference**
- Raised C++17 video pipeline throughput from 5 to 15 FPS on the same hardware and model, using threading, buffering and async OpenVINO inference on Intel Movidius VPUs.
- Profiled C++ inference and pre/post-processing hotspots with Intel VTune, targeting fixes in the CNN inference pipeline.
- Developed Python and C++ inference components test-first, writing tests before implementation and running them locally and through GitHub Actions before release.
- Wrote gtest unit tests and documented interfaces for the C++ inference path to support regression checks before deployment.
- Integrated Boost C++ libraries into production pipelines, resolving dependency and build issues to keep deployments reproducible.

**Model optimisation**
- Optimised architectures with quantisation-aware training, structured pruning and layer fusion in Keras and OpenVINO, cutting model size by 50% while holding production accuracy.
- Deployed quantised models with FP16/INT8, benchmarking accuracy, latency and memory trade-offs against real-time constraints on Intel edge targets.

**Vision systems**
- Built and maintained edge perception pipelines across three cameras on a roller and loader at multiple construction sites around Austin, Texas, supporting 24/7 monitoring.
- Used ByteTrack tracking to require persistent PPE violations across successive frames before recording incidents, filtering transient detection errors.
- Built fall detection software for construction-site safety, recognising worker falls from body keypoints produced by a pose estimation model.
- Built a driver alertness and liveness-check pilot with MediaPipe, designed to work reliably across varying lighting conditions.
- Implemented optical flow based ego-motion estimation feeding CNN classifiers in PyTorch to infer vehicle state, supporting collision avoidance on moving vehicles.
- Built YOLOv5 visual quality inspection for John Deere engine paintjobs on a conveyor line, detecting paint defects, contamination and colour inconsistency.
- Used Faster-RCNN for building Mask Detection/Covering models.
- Tuned camera and ISP settings to keep models reliable on RGB and IR streams across 24/7 operation, cutting false positives on IR and reducing manual recalibration.
- Ran adversarial-condition training and validation simulating occlusion, lighting variation and motion artefacts, cutting performance variance by 25%.
- Used confusion-matrix failure clustering and TIDE error analysis on COCO-format production data to diagnose recurring detector failures and prioritise dataset fixes across camera feeds.
- Evaluated DeepLabv3+, Mask R-CNN, U-Net and SegFormer for annotation review, foreground separation and failure analysis on industrial camera feeds.
- Built Matplotlib charts in Jupyter of training curves, confusion matrices, per-class metrics and production false-positive trends to guide model selection, retraining and failure debugging.

**Data and labelling**
- Automated labelling by repurposing existing detection models and added dataset versioning with DVC, cutting manual labelling effort by 80% on large real-world datasets.
- Built synthetic-data tooling to improve edge-case coverage, reducing manual labelling time by 60%.

**Cloud and backend**
- Built the complete Keras inference code for an Azure microservice, using queue-based processing to classify edge-detected helmets by colour for construction-site heatmaps.
- Improved PPE detection F1 by approximately 11% by splitting a combined PPE and helmet-colour model into a six-class edge detector and an Azure-hosted colour classifier.
- Built a watchdog application for the edge deployments with a REST API for service health and restart control, so failed inference services recovered without an engineer on site.
- Used multiprocessing to parallelise capture, inference and post-processing across cores on edge devices, keeping camera streams from blocking each other.
- Designed PostgreSQL tables and relationships for image-level person, vehicle and helmet counts and PPE incidents, and wrote reporting queries for operational analysis.
- Designed data handling and retention practices aligned with GDPR principles, including data minimisation and controlled access.

**Additional delivery**
- Built a low-latency computer vision PoC for a zinc ore refining plant in South Africa and a user-facing hazard detection application for an Oman-based client.
- Worked with hardware, software and QA teams to integrate perception modules into deployed systems and shape rollout decisions.

---

## PROJECTS

### Real-Time Vision Inference Pipeline (10/2026 - Present) -- github.com/Dexter-Fernandes/inference
- Built a multithreaded C++20 pipeline for files, cameras, RTSP and UDP streams, running YOLOv5s on TensorRT 8.5.3, with frames and device buffers allocated once at start.
- Built an ImGui desktop viewer for live runs, with a per-class legend and show/hide switches, a seven-segment FPS and box-count readout, and a per-stage timing display.
- Cut inference from 83 to 35.7 ms a frame by moving from cv::dnn to TensorRT and filtering detections on the GPU with a CUDA kernel, shrinking each download from 8.6 MB to about 150 KB.
- Raised throughput from 22.6 fps serial to 26.8 fps, the inference-bound ceiling on a GeForce 940MX, at 70 ms median latency; a latest-wins live policy cut latency 17% for 4% fps.
- Traced an NPP stream race with nsys that made detections differ between runs of the same binary, and fixed it so outputs match a serialised reference byte for byte.
- Wrote 82 GoogleTest tests, including GPU parity checks against CPU and cv::dnn references (288 of 288 detections matched), plus ThreadSanitizer runs on the queue, pool and ring.
- Published detections to other processes through a seqlock ring in POSIX shared memory (p50 3.2 µs) and added H.264, H.265 and VP9 encoding that cannot stall the pipeline.
- Built with Claude Code as the AI-assisted development workflow: all 53 commits in two weeks co-authored with Claude.

### ResumeTailorPro (08/2026 - Present) -- github.com/Dexter-Fernandes/ResumeTailorPro
- Built a 12-step agentic workflow in Claude Code and Codex that tailors a CV to a job listing. HTML assembly goes to a separate subagent, and both tools read one shared rules file.
- Wrote a Python guard script that runs as Claude Code hooks. It reads the session transcript to enforce the workflow's stages: it blocks template edits, locks the source CV once the plan is approved, and stops the subagent from running early.
- After every write, the script also checks each generated CV and cover letter for leftover placeholders, em dashes, unbalanced tags and word count. It blocks the agent until the file is fixed, and has an assert-based self-test.
- Built with Claude Code as the main development workflow: 34 commits in seven weeks, 30 co-authored with Claude. Added a headless-Chrome PDF renderer that checks page count and machine-readable text.

### DeepStream RTSP Pipeline (06/2026) -- github.com/Dexter-Fernandes/deepstream-rtsp-pipeline
- Built an end-to-end DeepStream 9.0 and GStreamer RTSP pipeline running YOLO detection and NvDCF tracking across 3 concurrent feeds, with metadata extraction, anonymisation and re-streamed output.
- Converted YOLO26n to a dynamic-batch TensorRT FP16 engine on 6GB VRAM Turing hardware, validating FP16 against FP32 accuracy and profiling p99 latency to sustain 29.7 FPS per stream live.
- Implemented a C++ and CUDA TensorRT decode plugin with IPluginV2DynamicExt, moving post-processing into the inference engine to support custom-layer deployment.
- Benchmarked IoU, NvDCF and NvSORT trackers on MOTA, IDF1, ID switches, fragmentation, FPS and VRAM impact to guide tracker selection.
- Designed a geometry-first cross-camera (MTMC) identity layer over per-camera DeepStream trackers, lifting pooled IDF1 from 0.198 to 0.245 on WildTrack.
- Fit uncertainty-aware ground-plane homographies per camera with a held-out quality gate (median <0.10m, p90 <0.30m), propagating foot-point pixel uncertainty into projection.
- Built a CPU-testable MTMC association core using constrained union-find clustering and mutual-nearest-neighbour matching, reaching 100% online/offline agreement across 10,608 rows.
- Added an optional DeepStream ReID SGIE for sparse appearance fusion; a 28% throughput hit for only 0.002 F1 gain over geometry-only led me to ship geometry as the default.
- Hardened cross-camera fusion for real deployments: derived NTP-based timestamps across RTSP sources, gated fusion on clock skew, and incremented reconnect generations to stop stale tracker-ID reuse.
- Instrumented the pipeline with structured JSON-line logging and a per-sensor health monitor tracking liveness, FPS vs expected and time-since-last-detection, flagging stalled streams in real time.
- Wrote a failure-mode playbook for stuck streams, silent detector degradation, OOM and silent reconnects, grounded in real logged events including a genuine nvtracker association bug.
- Built an automated model-promotion gate checking match-rate and mean-IoU against a signed SHA-256 manifest, and wired GPU smoke plus MOT17 integration tests into GitHub Actions CI.
- Ran an O(1)-inference confidence-threshold sweep against WildTrack ground truth, lifting operating-point F1 from 0.218 to 0.591 and logging results to Weights & Biases.
- Hardened the RTSP source path with TCP transport and NTP-synced clocks, cutting batched-push timeout from 4s to about one frame interval so one stalled source can't stall the shared batch.

### FinanceBench RAG Evaluation Harness (06/2026) -- github.com/Dexter-Fernandes/financebench-eval-harness
- Built an evaluation framework for FinanceBench measuring how well RAG and document-grounded QA systems answer using the right source evidence.
- Designed experiments across closed-book, oracle-context and dense RAG workflows to isolate whether failures came from retrieval, source selection or generation.
- Added LLM-as-judge scoring, evidence matching, citation checks, numeric matching and hallucination labels.
- Produced reproducible runs with automated tests, config-driven experiments, structured prediction outputs and Markdown reports, enabling regression checks between runs.
- Structured the harness as a 7-stage Python pipeline with 24 CLI subcommands: PDF ingestion, chunking, FAISS indexing, dense retrieval, generation with local Ollama models, scoring and reporting.
- Scored retrieval with doc, page and evidence-text hit@k plus MRR, and joined it with answer correctness in a 2x2 matrix to separate retrieval failures from reasoning failures.
- Wrote unit-aware numeric matching so equivalent answers such as $1.577B and 1,577M score as correct, which plain string matching marks wrong.
- Ran two independent LLM judges, one for answer correctness and one for grounding, so a right answer with a wrong citation or a faithfully cited wrong answer is not masked.
- Built a 7-label grounding taxonomy, 5 rule-based hallucination flags and a deterministic root-cause classifier, with a drill-down command for single failed questions.
- Compared 5 local embedding models under identical chunking, validating a SHA-256 corpus hash so hit-rate differences reflect the model, not the input data.
- Decoupled scoring from generation so a new judge config re-scores a run in seconds, and snapshotted the full YAML config per run for auditability.
- Wrote 887 tests that run offline using a mock LLM and SHA-256 deterministic mock embeddings, exercising real FAISS indexing with no external services.

### ROS2 SLAM and Nav2 Simulation (02/2026) -- github.com/Dexter-Fernandes/ClutterBot-SLAM
- Built a simulation-based robotics stack in ROS2 Jazzy and Gazebo Harmonic to evaluate LiDAR-centric SLAM, LiDAR and RGB fusion SLAM, and autonomous navigation in structured scenarios.
- Benchmarked RTAB-Map, LIO-SAM, Cartographer and GLIM across 2D and 3D LiDAR configurations, comparing mapping and localisation behaviour to support system selection.
- Developed ROS2 nodes, launch files and parameterised configs in C++ and Python, using tf2, message synchronisation and timestamp alignment to debug transform timing issues.
- Implemented point cloud filtering, segmentation and registration with PCL and Open3D, and added an EKF localisation layer with robot_localization fusing wheel odometry and IMU.
- Containerised the stack with Docker on Linux and managed versioning in Git for reproducible builds across development environments.

### Modern Edge CV Benchmarking (03/2026) -- github.com/Dexter-Fernandes/Modern-Edge-CV-Benchmarking
- Benchmarked modern PyTorch detectors including YOLOv8, YOLOv10, YOLO26 and RT-DETR on accuracy, latency and model size to compare deployment suitability for edge targets.
- Extended the comparison to EfficientViT, Grounding DINO, MobileSAM and Depth Anything v2 to assess whether open-vocabulary, segmentation and depth models are viable at the edge.
- Evaluated Vision Transformer and foundation-model approaches across detection, segmentation, depth estimation and open-vocabulary understanding.
- Exported models to ONNX and tested OpenVINO deployment paths, comparing mAP, inference time and model size to support model selection for low-latency systems.

---

## EDUCATION

### University of Bristol -- MSc Robotics, Merit (09/2023 - 09/2024, Bristol, England)
Dissertation: Radiological SLAM
- Built a UGV for real-time radiological mapping on a Clearpath Husky, overlaying Symetrica VeriFinder gamma dose rates on LiDAR-only RTAB-Map SLAM from a Velodyne VLP-16.
- Integrated VLP-16 LiDAR, RealSense D435i and VeriFinder in ROS2 Foxy inside an Ubuntu 20.04 Docker container, bridged to the Husky's ROS1 Melodic stack via ROS1 Noetic.
- Wrote low-latency code handling VeriFinder API requests over USB-RNDIS for dose rate and count rate, publishing both as ROS topics for real-time radiation mapping.
- Tuned 14 RTAB-Map ICP, odometry, loop closure and memory parameters for indoor high-detail and outdoor feature-scarce scenes, using scan-to-map point-to-plane ICP and g2o.
- Split compute between a laptop running RTAB-Map and the Husky's NVIDIA Jetson AGX Xavier, which handled wheel odometry, IMU and joystick teleoperation over wired Ethernet.
- Used and upgraded NVIDIA JetPack on the Husky's NVIDIA Jetson AGX Xavier during MSc dissertation development.
- Simulated 2D and 3D SLAM and waypoint navigation for the Husky in Gazebo on ROS2 Humble, building a ROS-Gazebo bridge, before running experiments on the real robot.
- Ran 5 teleoperated field trials at Symetrica's office and warehouse, localising Cs-137 and Ba-133 sources on point cloud maps, including multiple sources and high background radiation.

### Visvesvaraya National Institute of Technology -- BTech Electrical and Electronics Engineering (07/2016 - 05/2020, Nagpur, India)
- Foundation in signals, systems, embedded hardware and control, which later supported work in real-time AI, sensor systems and robotics software.

---

## ADDITIONAL EXPERIENCE

### GrowthStage -- Technical Assessor, Computer Vision and Software Engineering (05/2026 - Present, Remote)
- Assess robotics, computer vision and software candidates on perception, SLAM, deployment, systems-level thinking and production readiness; write and calibrate technical evaluation rubrics.

### Taco Bell -- Service Champion / Team Trainer (09/2024 - Present, Bristol, England)
- Onboard, coach and sign off new staff on station procedures and standards; coordinate the team during peak shifts and resolve customer escalations.

---

## CERTIFICATIONS AND AWARDS
- Building RAG Agents with LLMs, NVIDIA (06/2026)
- Deep Learning Specialisation, deeplearning.ai (07/2019)
- Best Speaker award, ABC Toastmasters Club (01/2020)

---

## SKILLS (master pool, cut down per application)

**Languages:** Python, C++17, C++20, CUDA C++, Bash, SQL

**Computer vision and deep learning:** object detection, image classification, Faster R-CNN, semantic and instance segmentation (Mask R-CNN, DeepLabv3+, U-Net, SegFormer), object tracking (ByteTrack, NvDCF, NvSORT), optical flow, anomaly detection, defect detection, data augmentation, convolutional neural networks (CNNs), YOLO (v5/v8/v10/v26), RT-DETR, EfficientDet, EfficientViT, Grounding DINO, MobileSAM, Depth Anything v2, PyTorch, TensorFlow, Keras, OpenCV, scikit-image, torchvision, Pillow, NumPy, HuggingFace

**Edge inference and optimisation:** TensorRT (custom plugins, dynamic batching), OpenVINO, ONNX, quantisation-aware training, post-training quantisation, FP16/INT8, structured pruning, layer fusion, latency and throughput profiling, VRAM profiling, NVIDIA NPP, Nsight Systems (nsys), Intel VTune, Intel Movidius Myriad VPU, Intel Core i7 industrial edge (VTC7252-7C4IP), NVIDIA Jetson AGX Xavier, NVIDIA JetPack

**Video pipelines:** NVIDIA DeepStream 6.x/9.0, GStreamer, FFmpeg, libavcodec, RTSP, nvinfer, nvstreammux, nvtracker, nvdsosd, NvDCF, NvSORT, ByteTrack, multi-stream video analytics, multi-camera synchronisation, multi-target multi-camera (MTMC) tracking, homography calibration, ground-plane projection, union-find clustering, ISP and camera tuning (RGB and IR)

**Robotics and SLAM:** ROS2 (Robot Operating System 2) Humble, Jazzy and Foxy, ROS1 Noetic and Melodic, ROS1-ROS2 bridging, rclcpp, rclpy, tf2, rosbag2, Gazebo Harmonic, RTAB-Map, LIO-SAM, Cartographer, GLIM, Nav2, LiDAR SLAM, pose graph optimisation, ICP (Iterative Closest Point), scan matching, sensor fusion, PCL (Point Cloud Library), Open3D, Eigen, g2o, robot_localization, EKF

**LLMs and retrieval:** RAG pipelines, dense and hybrid retrieval, FAISS, ChromaDB, BM25, cross-encoder reranking, reciprocal rank fusion, LangChain, LangGraph, LangSmith, LLM-as-judge, hallucination detection, embedding model evaluation, Ollama, structured outputs, Pydantic, MCP, fine-tuning, LoRA

**MLOps and experimentation:** MLflow, DVC (Data Version Control), Apache Airflow, Apache Kafka, Optuna, Weights & Biases, Jupyter, CVAT (Computer Vision Annotation Tool), automated labelling, dataset versioning, synthetic data generation, benchmarking harnesses, ablation studies, hypothesis testing, A/B testing, chi-squared test, SciPy, Bayesian optimisation, failure-mode analysis, drift tracking, Grad-CAM, TIDE (Toolbox for Identifying Detection Errors), COCO annotation format, model-promotion gates

**Production and cloud:** Docker, CI/CD, GitHub Actions, Git, CMake, test-driven development, pytest, unittest, gtest, ThreadSanitizer, linting, regression checks, Microsoft Azure, REST API design, FastAPI, containerised microservices, queue-based async processing, multiprocessing, POSIX shared memory, PostgreSQL, Django (views, templates, forms), Bootstrap, ImGui, structured logging, timeouts and retries, health monitoring, health checks, observability, production monitoring, Linux

**Time series and classical ML:** MultiRocket, gradient boosting, random forests, scikit-learn, Pandas, multivariate time-series classification

**Professional:** technical leadership, mentoring, Agile and Scrum, Jira, stakeholder communication, cross-functional delivery

---

## KNOWN GAPS (reference only, never CV content)

Nothing below may be claimed. Use it at Step 3 to mark requirements as Missing rather than stretching adjacent evidence.

- **AWS:** Azure only. Many UK backend listings name AWS and keyword screens filter on it.
- **Infrastructure as code:** no Terraform, CDK, CloudFormation or Ansible.
- **Backend breadth:** no evidence of auth, API versioning, schema migrations, rate limiting or high request load.
- **Frontend:** Django templates and Bootstrap are server-rendered UI. Enough for "built internal tooling", not for a full-stack or frontend role (React or Vue, TypeScript, client-side state).
- **Test-first scope:** confirmed only that tests were written before implementation and run locally and through GitHub Actions, at Esbaar and LivNSense. Never claim a failing test per ticket, a test per production failure, or that tests enabled the 5 to 15 FPS refactor. Specific test scenarios are unverified.
- **LivNSense unverified details:** the ~11% F1 gain may be relative or percentage points; do not state which. Specific Azure services and database performance or integrity mechanisms are not recalled; add none. The six edge classes were person, vehicle, vest_on, vest_off, helmet_on and helmet_off.
- **Framing for generalist backend roles:** the evidence reads as CV-specialist. Lead with LivNSense Azure, PostgreSQL and C++ work, and Esbaar Kafka and reliability work, not YOLO.
