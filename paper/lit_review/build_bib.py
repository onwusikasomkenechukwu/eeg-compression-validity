"""Builds paper/mlhc/references.bib and paper/lit_review/citations_verified.csv from one table.
Every entry was checked on 2026-11-28 against the source in its `verified` field (PubMed record,
arXiv listing, or publisher/proceedings page): title, authors, year, venue. `cited_for` is the claim
the paper uses it for; it was checked against the abstract or, for audit rows, the full text."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = []


def add(key, typ, verified, cited_for, **f):
    R.append((key, typ, verified, cited_for, f))


# --- Compressed / low-power seizure detectors (review core) ---
add("liu2021edge", "article", "PubMed 33794507", "8-bit fixed point on an MCU; event FP/h for the compressed model only",
    author="Liu, Xilin and Richardson, Andrew G.", title="Edge deep learning for neural implants: a case study of seizure detection and prediction",
    journal="Journal of Neural Engineering", volume="18", number="4", year="2021", doi="10.1088/1741-2552/abf473")
add("bahr2021riscv", "article", "PubMed 34201480", "16-bit fixed point on GAP8; sensitivity drop 90% to 85% after deployment; FP/h counted in windows",
    author="Bahr, Andreas and Schneider, Matthias and Francis, Maria Avitha and Lehmann, Hendrik M. and Barg, Igor and Buschhoff, Anna-Sophia and Wulff, Peer and Strunskus, Thomas and Faupel, Franz",
    title="Epileptic Seizure Detection on an Ultra-Low-Power Embedded {RISC-V} Processor Using a Convolutional Neural Network",
    journal="Biosensors", volume="11", number="7", year="2021", doi="10.3390/bios11070203")
add("busia2022eegformer", "inproceedings", "IEEE Xplore 9948637 (authors resolved there)", "original EEGformer; 73% of seizures, 15.2 s latency",
    author="Busia, Paola and Cossettini, Andrea and Ingolfsson, Thorir Mar and Benatti, Simone and Burrello, Alessio and Scherer, Moritz and Scrugli, Matteo Antonio and Meloni, Paolo and Benini, Luca",
    title="{EEGformer}: Transformer-Based Epilepsy Detection on Raw {EEG} Traces for Low-Channel-Count Wearable Continuous Monitoring Devices",
    booktitle="IEEE Biomedical Circuits and Systems Conference (BioCAS)", year="2022", doi="10.1109/BioCAS54905.2022.9948637")
add("busia2024eegformer", "article", "PubMed 38261487", "EEGformer, Table I architecture; 32/44 seizures, 0.15 FP/h on CHB-MIT; INT8 on MCUs",
    author="Busia, Paola and Cossettini, Andrea and Ingolfsson, Thorir Mar and Benatti, Simone and Burrello, Alessio and Jung, Victor J. B. and Scherer, Moritz and Scrugli, Matteo A. and Bernini, Adriano and Ducouret, Pauline and Ryvlin, Philippe and Meloni, Paolo and Benini, Luca",
    title="Reducing False Alarms in Wearable Seizure Detection With {EEGformer}: A Compact Transformer Model for {MCUs}",
    journal="IEEE Transactions on Biomedical Circuits and Systems", volume="18", number="3", year="2024", doi="10.1109/TBCAS.2024.3357509")
add("li2022memristive", "article", "PubMed 35737626", "QAT for low-resolution crossbars; accuracy only",
    author="Li, Chenqi and Lammie, Corey and Dong, Xuening and Amirsoleimani, Amirali and Azghadi, Mostafa Rahimi and Genov, Roman",
    title="Seizure Detection and Prediction by Parallel Memristive Convolutional Neural Networks",
    journal="IEEE Transactions on Biomedical Circuits and Systems", volume="16", number="4", year="2022", doi="10.1109/TBCAS.2022.3185584")
add("zheng2023kd", "inproceedings", "arXiv 2304.06038; ECML PKDD 2023 (DBLP)", "knowledge distillation to fewer channels; F1/AUROC",
    author="Zheng, Qinyue and Venkitaraman, Arun and Petravic, Simona and Frossard, Pascal",
    title="Knowledge Distillation with Graph Neural Networks for Epileptic Seizure Detection",
    booktitle="Machine Learning and Knowledge Discovery in Databases (ECML PKDD)", year="2023", doi="10.1007/978-3-031-43427-3_33")
add("ingolfsson2023epidenet", "inproceedings", "arXiv 2309.07135; BioCAS 2023 (ETH research collection)", "EpiDeNet; SSWCE loss; INT8 on Cortex-M and GAP; FP/h counted in windows",
    author="Ingolfsson, Thorir Mar and others", title="{EpiDeNet}: An Energy-Efficient Approach to Seizure Detection for Embedded Systems",
    booktitle="IEEE Biomedical Circuits and Systems Conference (BioCAS)", year="2023", doi="10.1109/BioCAS58349.2023.10388554")
add("reisinger2025preprocessing", "article", "PubMed 40586847", "INT8 CNN on an MCU with SzCORE event metrics, compressed model only; lower bit resolution lowers sensitivity",
    author="Reisinger, Patrick and Larochelle, Jonathan and Abkai, Ciamak and Kalousios, Sotirios and Zabler, Nico and D{\\\"u}mpelmann, Matthias and Schulze-Bonhage, Andreas and Woias, Peter and Comella, Laura",
    title="The impact of {EEG} preprocessing parameters on ultra-low-power seizure detection",
    journal="Epilepsia", volume="66", number="10", year="2025", doi="10.1111/epi.18521")
add("harshit2025pruning", "misc", "arXiv 2509.05190 (arXiv API)", "structured pruning; accuracy and F1",
    author="Harshit, N. and Mounvik, K.", title="Accuracy-Constrained {CNN} Pruning for Efficient and Reliable {EEG}-Based Seizure Detection",
    howpublished="arXiv:2509.05190", year="2025")
add("hizem2025tinyml", "article", "PMC12336407; DOI 10.1177/11795972241283101", "TinyML deployment; accuracy 'almost unchanged'",
    author="Hizem and others", title="Sustainable E-Health: Energy-Efficient Tiny {AI} for Epileptic Seizure Detection via {EEG}",
    journal="Biomedical Engineering and Computational Biology", volume="16", year="2025", doi="10.1177/11795972241283101")
add("shayesteroodi2026reducing", "misc", "arXiv 2606.12742 (arXiv API)", "8-bit and 4-bit (LQ-Net) quantization; AUROC/F1",
    author="{Shayeste Roodi} and others", title="Reducing the Complexity of Deep Learning Models for {EEG} Analysis on Wearable Devices",
    howpublished="arXiv:2606.12742", year="2026")
add("tegon2026femba", "misc", "arXiv 2603.26716", "QAT to 2-bit weights of an EEG foundation model; AUROC/accuracy",
    author="Tegon, Anna and others", title="{FEMBA} on the Edge: Physiologically-Aware Pre-Training, Quantization, and Deployment",
    howpublished="arXiv:2603.26716", year="2026")
add("ahlawat2026efficient", "misc", "arXiv 2607.16296", "INT8 PTQ/QAT, channel pruning; window AUROC; the confirmatory detector",
    author="Ahlawat, Kartikey", title="Efficient {EEG} Seizure Detection Using {INT8} Quantization, Channel Pruning, and Spiking Neural Networks",
    howpublished="arXiv:2607.16296", year="2026")
add("truong2018integer", "article", "DOI 10.1109/JETCAS.2018.2842761 (Unpaywall, Univ. Melbourne record)", "integer CNN for seizure detection",
    author="Truong, Nhan Duy and others", title="Integer Convolutional Neural Network for Seizure Detection",
    journal="IEEE Journal on Emerging and Selected Topics in Circuits and Systems", volume="8", number="4", year="2018", doi="10.1109/JETCAS.2018.2842761")
add("hugle2018early", "inproceedings", "arXiv 1806.04549; IJCNN 2018 (Crossref)", "uncompressed CNN on an MCU reporting latency and false detections",
    author="H{\\\"u}gle, Maria and others", title="Early Seizure Detection with an Energy-Efficient Convolutional Neural Network on an Implantable Microcontroller",
    booktitle="International Joint Conference on Neural Networks (IJCNN)", year="2018", doi="10.1109/IJCNN.2018.8489493")
add("heller2018hardware", "inproceedings", "PubMed 30440858", "uW CNN on an MCU; 20.7 fp/h, 3.4 s delay",
    author="Heller, Simon and H{\\\"u}gle, Maria and Nematollahi, Iman and Manzouri, Farrokh and D{\\\"u}mpelmann, Matthias and Schulze-Bonhage, Andreas and Boedecker, Joschka and Woias, Peter",
    title="Hardware Implementation of a Performance and Energy-optimized Convolutional Neural Network for Seizure Detection",
    booktitle="Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)", year="2018", doi="10.1109/EMBC.2018.8512735")
add("lee2021riscv", "article", "PubMed 34181550", "fixed-point CNN coprocessor; accuracy 97.8% float vs 93.5% fixed point",
    author="Lee, Shuenn-Yuh and Hung, Yi-Wen and Chang, Yao-Tse and Lin, Chou-Ching and Shieh, Gia-Shing",
    title="{RISC-V} {CNN} Coprocessor for Real-Time Epilepsy Detection in Wearable Application",
    journal="IEEE Transactions on Biomedical Circuits and Systems", volume="15", number="4", year="2021", doi="10.1109/TBCAS.2021.3092744")
add("lee2025rvdlaha", "article", "PubMed 39137083", "16-bit fixed point vs float accuracy (99.5% vs 99.3%)",
    author="Lee, Shuenn-Yuh and Ku, Ming-Yueh and Tsai, Yen-Hsing and Lin, Chou-Ching",
    title="{RVDLAHA}: An {RISC-V} {DLA} Hardware Architecture for On-Device Real-Time Seizure Detection and Personalization in Wearable Applications",
    journal="IEEE Transactions on Biomedical Circuits and Systems", volume="19", number="1", year="2025", doi="10.1109/TBCAS.2024.3442250")
add("kalousios2025rf", "article", "PubMed 40354815", "INT8 vs FP32 random forests on an MCU; false stimulations per hour",
    author="Kalousios, Sotirios and Larochelle, Jonathan and Zabler, Nicolas and Locker, Nico and Woias, Peter and Comella, Laura Maria and Schulze-Bonhage, Andreas and D{\\\"u}mpelmann, Matthias",
    title="Memory optimized random forest classifier for {EEG} seizure detection in implantable monitoring and closed-loop neurostimulation devices",
    journal="Journal of Neural Engineering", volume="22", number="3", year="2025", doi="10.1088/1741-2552/add76f")
add("qiu2023lightseizurenet", "article", "PubMed 36417737", "kernel-wise pruning; window accuracy",
    author="Qiu, Siyuan and Wang, Wenjin and Jiao, Hailong", title="{LightSeizureNet}: A Lightweight Deep Learning Model for Real-Time Epileptic Seizure Detection",
    journal="IEEE Journal of Biomedical and Health Informatics", volume="27", number="4", year="2023", doi="10.1109/JBHI.2022.3223970")
add("aghazadeh2020cs", "article", "PubMed 33011647", "compressively sensed EEG on an ultra-low-power SoC (signal, not model, compression)",
    author="Aghazadeh, Roghayeh and Frounchi, Javad and Montagna, Fabio and Benatti, Simone",
    title="Scalable and energy efficient seizure detection based on direct use of compressively-sensed {EEG} data on an ultra low power multi-core architecture",
    journal="Computers in Biology and Medicine", volume="125", year="2020", doi="10.1016/j.compbiomed.2020.104004")
add("baghersalimi2022kd", "misc", "arXiv 2208.00885 (arXiv API)", "many-to-one knowledge distillation for low-power wearables",
    author="Baghersalimi and others", title="Many-to-One Knowledge Distillation of Real-Time Epileptic Seizure Detection for Low-Power Wearable Internet of Things Systems",
    howpublished="arXiv:2208.00885", year="2022")
add("werner2024energy", "misc", "arXiv 2406.16948 (arXiv API)", "energy-efficient seizure detection for low-power applications",
    author="Werner and others", title="Energy-Efficient Seizure Detection Suitable for low-power Applications", howpublished="arXiv:2406.16948", year="2024")
add("stiehl2026btE", "misc", "arXiv 2606.11970 (arXiv API)", "behind-the-ear montage seizure detection",
    author="Stiehl and others", title="Low-Density {EEG} for Seizure Detection: Evaluating {CNN-RNN} Architectures on a Behind-the-Ear Montage Setup",
    howpublished="arXiv:2606.11970", year="2026")
add("johny2026gains", "misc", "arXiv 2611.26929 (arXiv API)", "reported CHB-MIT gains disappear under matched evaluation",
    author="Johny and others", title="Large Reported {CHB-MIT} Adaptation Gains Disappear with Pretrained Encoders and Matched Probes",
    howpublished="arXiv:2611.26929", year="2026")

# --- Datasets and evaluation ---
add("goldberger2000physionet", "article", "PubMed 10851218", "PhysioNet (CHB-MIT host)",
    author="Goldberger, A. L. and Amaral, L. A. and Glass, L. and Hausdorff, J. M. and Ivanov, P. C. and Mark, R. G. and Mietus, J. E. and Moody, G. B. and Peng, C. K. and Stanley, H. E.",
    title="{PhysioBank}, {PhysioToolkit}, and {PhysioNet}: components of a new research resource for complex physiologic signals",
    journal="Circulation", volume="101", number="23", year="2000", doi="10.1161/01.cir.101.23.e215")
add("shoeb2010application", "inproceedings", "ICML 2010 proceedings (mlanthology); PDF on PhysioNet", "CHB-MIT; patient-specific detection",
    author="Shoeb, Ali H. and Guttag, John V.", title="Application of Machine Learning To Epileptic Seizure Detection",
    booktitle="International Conference on Machine Learning (ICML)", year="2010")
add("detti2020siena", "article", "MDPI Processes 8(7):846", "Siena Scalp EEG database (14 patients, 512 Hz)",
    author="Detti, Paolo and Vatti, Giampaolo and Zabalo Manrique de Lara, Garazi",
    title="{EEG} Synchronization Analysis for Seizure Prediction: A Study on Data of Noninvasive Recordings",
    journal="Processes", volume="8", number="7", year="2020", doi="10.3390/pr8070846")
add("bhagubai2025seizeit2", "article", "PubMed 40664714", "SeizeIT2: 125 patients, >11,000 h, 883 focal seizures, behind-the-ear EEG",
    author="Bhagubai, Miguel and Chatzichristos, Christos and Swinnen, Lauren and Macea, Jaiver and Zhang, Jingwei and Lagae, Lieven and Jansen, Katrien and Schulze-Bonhage, Andreas and Sales, Francisco and Mahler, Benno and Weber, Yvonne and Van Paesschen, Wim and De Vos, Maarten",
    title="{SeizeIT2}: Wearable Dataset Of Patients With Focal Epilepsy", journal="Scientific Data", volume="12", number="1", year="2025", doi="10.1038/s41597-025-05580-x")
add("shah2018tusz", "article", "PubMed 30487743", "TUSZ corpus", author="Shah, Vinit and others", title="The Temple University Hospital Seizure Detection Corpus",
    journal="Frontiers in Neuroinformatics", volume="12", year="2018", doi="10.3389/fninf.2018.00083")
add("dan2024szcore", "article", "PubMed 39292446", "SzCORE event scoring and validation standard",
    author="Dan, Jonathan and Pale, Una and Amirshahi, Alireza and Cappelletti, William and Ingolfsson, Thorir Mar and Wang, Xiaying and Cossettini, Andrea and Bernini, Adriano and Benini, Luca and Beniczky, S{\\'a}ndor and Atienza, David and Ryvlin, Philippe",
    title="{SzCORE}: Seizure Community Open-Source Research Evaluation framework for the validation of electroencephalography-based automated seizure detection algorithms",
    journal="Epilepsia", volume="66", number="Suppl 3", year="2025", doi="10.1111/epi.18113")
add("samanos2025benchmark", "inproceedings", "PubMed 41336388", "re-implementations under SzCORE diverge from reported performance; low precision",
    author="Samanos, Clement and Dan, Jonathan and Atienza, David", title="Benchmark of {EEG}-based seizure detection algorithms with {SzCORE}",
    booktitle="Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)", year="2025", doi="10.1109/EMBC58623.2025.11254038")
add("ziyabari2017metrics", "misc", "arXiv 1712.10107", "event-level metrics for EEG (TAES)",
    author="Ziyabari, Saeedeh and Shah, Vinit and Golmohammadi, Meysam and Obeid, Iyad and Picone, Joseph",
    title="Objective evaluation metrics for automatic classification of {EEG} events", howpublished="arXiv:1712.10107", year="2017")

# --- Clinical need ---
add("beniczky2021guideline", "article", "PubMed 33666944", "ILAE-IFCN guideline on wearable seizure detection",
    author="Beniczky, S{\\'a}ndor and Wiebe, Samuel and Jeppesen, Jesper and Tatum, William O. and Brazdil, Milan and Wang, Yuping and Herman, Susan T. and Ryvlin, Philippe",
    title="Automated seizure detection using wearable devices: A clinical practice guideline of the {International League Against Epilepsy} and the {International Federation of Clinical Neurophysiology}",
    journal="Epilepsia", volume="62", number="3", year="2021", doi="10.1111/epi.16818")
add("ryvlin2013mortemus", "article", "PubMed 24012372", "SUDEP follows GTCS within minutes",
    author="Ryvlin, Philippe and others", title="Incidence and mechanisms of cardiorespiratory arrests in epilepsy monitoring units ({MORTEMUS}): a retrospective study",
    journal="The Lancet Neurology", volume="12", number="10", year="2013", doi="10.1016/S1474-4422(13)70214-X")
add("langan2005sudep", "article", "PubMed 15824334", "nocturnal supervision protects against SUDEP",
    author="Langan, Y. and Nashef, L. and Sander, J. W.", title="Case-control study of {SUDEP}", journal="Neurology", volume="64", number="7", year="2005",
    doi="10.1212/01.WNL.0000156352.61328.CB")
add("lamberts2012nocturnal", "article", "PubMed 22192074", "SUDEP mostly sleep-related and unwitnessed",
    author="Lamberts, Robert J. and Thijs, Roland D. and Laffan, Aoife and Langan, Yvonne and Sander, Josemir W.",
    title="Sudden unexpected death in epilepsy: people with nocturnal seizures may be at highest risk", journal="Epilepsia", volume="53", number="2", year="2012",
    doi="10.1111/j.1528-1167.2011.03360.x")
add("gainzalein2018jama", "article", "PubMed 29356811", "treatment delay worsens outcomes in refractory status epilepticus",
    author="Ga{\\'i}nza-Lein, Marina and others", title="Association of Time to Treatment With Short-term Outcomes for Pediatric Patients With Refractory Convulsive Status Epilepticus",
    journal="JAMA Neurology", volume="75", number="4", year="2018", doi="10.1001/jamaneurol.2017.4382")
add("gainzalein2019timing", "article", "PubMed 29884518", "time-sensitive treatment of status epilepticus",
    author="Ga{\\'i}nza-Lein, Marina and S{\\'a}nchez Fern{\\'a}ndez, Iv{\\'a}n and Ulate-Campos, Adriana and Loddenkemper, Tobias and Ostendorf, Adam P.",
    title="Timing in the treatment of status epilepticus: From basics to the clinic", journal="Seizure", volume="68", year="2019", doi="10.1016/j.seizure.2018.05.021")
add("sanchez2018delays", "article", "PubMed 29643084", "factors in treatment delays",
    author="S{\\'a}nchez Fern{\\'a}ndez, Iv{\\'a}n and others", title="Factors associated with treatment delays in pediatric refractory convulsive status epilepticus",
    journal="Neurology", volume="90", number="19", year="2018", doi="10.1212/WNL.0000000000005488")
add("elger2018underreporting", "article", "PubMed 29452687", "patients document fewer than half their seizures",
    author="Elger, Christian E. and Hoppe, Christian", title="Diagnostic challenges in epilepsy: seizure under-reporting and seizure detection",
    journal="The Lancet Neurology", volume="17", number="3", year="2018", doi="10.1016/S1474-4422(18)30038-3")
add("vandevel2016users", "article", "PubMed 27454332", "users accept about one false alarm per seizure",
    author="Van de Vel, Anouk and Smets, Katrien and Wouters, Kristien and Ceulemans, Berten", title="Automated non-{EEG} based seizure detection: Do users have a say?",
    journal="Epilepsy \\& Behavior", volume="62", year="2016", doi="10.1016/j.yebeh.2016.06.029")

# --- Quantization and TinyML ---
add("jacob2018quantization", "inproceedings", "CVF open access; arXiv 1712.05877", "integer-only 8-bit inference",
    author="Jacob, Benoit and Kligys, Skirmantas and Chen, Bo and Zhu, Menglong and Tang, Matthew and Howard, Andrew and Adam, Hartwig and Kalenichenko, Dmitry",
    title="Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference",
    booktitle="IEEE Conference on Computer Vision and Pattern Recognition (CVPR)", year="2018", doi="10.1109/CVPR.2018.00286")
add("krishnamoorthi2018whitepaper", "misc", "arXiv 1806.08342", "8-bit PTQ within about 2% of float; QAT",
    author="Krishnamoorthi, Raghuraman", title="Quantizing deep convolutional networks for efficient inference: A whitepaper", howpublished="arXiv:1806.08342", year="2018")
add("nagel2021whitepaper", "misc", "arXiv 2106.08295", "PTQ usually enough at 8 bits; QAT for lower",
    author="Nagel, Markus and Fournarakis, Marios and Amjad, Rana Ali and Bondarenko, Yelysei and van Baalen, Mart and Blankevoort, Tijmen",
    title="A White Paper on Neural Network Quantization", howpublished="arXiv:2106.08295", year="2021")
add("gholami2021survey", "incollection", "arXiv 2103.13630 (book chapter, Low-Power Computer Vision)", "quantization survey",
    author="Gholami, Amir and Kim, Sehoon and Dong, Zhen and Yao, Zhewei and Mahoney, Michael W. and Keutzer, Kurt",
    title="A Survey of Quantization Methods for Efficient Neural Network Inference", booktitle="Low-Power Computer Vision", year="2022")
add("hooker2019forget", "misc", "arXiv 1911.05248", "compression preserves top-line accuracy but changes behaviour on a subset",
    author="Hooker, Sara and Courville, Aaron and Clark, Gregory and Dauphin, Yann and Frome, Andrea", title="What Do Compressed Deep Neural Networks Forget?",
    howpublished="arXiv:1911.05248", year="2019")
add("lin2020mcunet", "inproceedings", "NeurIPS 2020 proceedings; arXiv 2007.10319", "deep learning on microcontrollers",
    author="Lin, Ji and Chen, Wei-Ming and Lin, Yujun and Cohn, John and Gan, Chuang and Han, Song", title="{MCUNet}: Tiny Deep Learning on {IoT} Devices",
    booktitle="Advances in Neural Information Processing Systems (NeurIPS)", year="2020")
add("banbury2021mlperftiny", "inproceedings", "NeurIPS 2021 Datasets and Benchmarks; arXiv 2106.07597", "TinyML benchmark (accuracy, latency, energy)",
    author="Banbury, Colby and Reddi, Vijay Janapa and Torelli, Peter and Jeffries, Nat and Kiraly, Csaba and Holleman, Jeremy and others", title="{MLPerf} Tiny Benchmark",
    booktitle="NeurIPS Datasets and Benchmarks Track", year="2021")

# --- Statistics, reporting, reproducibility ---
add("efron1993bootstrap", "book", "Routledge listing; library catalogue (Chapman & Hall 1993)", "bootstrap",
    author="Efron, Bradley and Tibshirani, Robert J.", title="An Introduction to the Bootstrap", publisher="Chapman \\& Hall", year="1993")
add("schuirmann1987tost", "article", "PubMed 3450848", "two one-sided tests for equivalence",
    author="Schuirmann, D. J.", title="A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability",
    journal="Journal of Pharmacokinetics and Biopharmaceutics", volume="15", number="6", year="1987", doi="10.1007/BF01068419")
add("lakens2017equivalence", "article", "PubMed 28736600", "equivalence testing to support absence of a meaningful effect",
    author="Lakens, Dani{\\\"e}l", title="Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses",
    journal="Social Psychological and Personality Science", volume="8", number="4", year="2017", doi="10.1177/1948550617697177")
add("seabold2010statsmodels", "inproceedings", "SciPy 2010 proceedings", "mixed-effects model software",
    author="Seabold, Skipper and Perktold, Josef", title="Statsmodels: Econometric and Statistical Modeling with Python",
    booktitle="Proceedings of the 9th Python in Science Conference", year="2010", doi="10.25080/Majora-92bf1922-011")
add("vickers2006dca", "article", "PubMed 17099194", "decision curves weigh false positives against false negatives",
    author="Vickers, Andrew J. and Elkin, Elena B.", title="Decision curve analysis: a novel method for evaluating prediction models",
    journal="Medical Decision Making", volume="26", number="6", year="2006", doi="10.1177/0272989X06295361")
add("nosek2018prereg", "article", "PubMed 29531091", "preregistration separates prediction from postdiction",
    author="Nosek, Brian A. and Ebersole, Charles R. and DeHaven, Alexander C. and Mellor, David T.", title="The preregistration revolution",
    journal="Proceedings of the National Academy of Sciences", volume="115", number="11", year="2018", doi="10.1073/pnas.1708274114")
add("pineau2021reproducibility", "article", "JMLR 22(164)", "ML reproducibility program",
    author="Pineau, Joelle and Vincent-Lamarre, Philippe and Sinha, Koustuv and Larivi{\\`e}re, Vincent and Beygelzimer, Alina and d'Alch{\\'e}-Buc, Florence and Fox, Emily and Larochelle, Hugo",
    title="Improving Reproducibility in Machine Learning Research (A Report from the {NeurIPS} 2019 Reproducibility Program)",
    journal="Journal of Machine Learning Research", volume="22", number="164", year="2021")
add("gundersen2018reproducibility", "inproceedings", "AAAI-18 proceedings; DOI 10.1609/aaai.v32i1.11503", "AI papers document 20-30% of reproducibility variables",
    author="Gundersen, Odd Erik and Kjensmo, Sigbj{\\o}rn", title="State of the Art: Reproducibility in Artificial Intelligence",
    booktitle="AAAI Conference on Artificial Intelligence", year="2018", doi="10.1609/aaai.v32i1.11503")
add("kapoor2023leakage", "article", "PubMed 37720327", "leakage and reproducibility failures in ML-based science",
    author="Kapoor, Sayash and Narayanan, Arvind", title="Leakage and the reproducibility crisis in machine-learning-based science",
    journal="Patterns", volume="4", number="9", year="2023", doi="10.1016/j.patter.2023.100804")
add("varoquaux2022failures", "article", "PubMed 35413988", "methodological failures in medical ML evaluation",
    author="Varoquaux, Ga{\\\"e}l and Cheplygina, Veronika", title="Machine learning for medical imaging: methodological failures and recommendations for the future",
    journal="npj Digital Medicine", volume="5", number="1", year="2022", doi="10.1038/s41746-022-00592-y")
add("collins2024tripodai", "article", "PubMed 38626948", "reporting guidance for ML prediction models",
    author="Collins, Gary S. and others", title="{TRIPOD+AI} statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods",
    journal="BMJ", volume="385", year="2024", doi="10.1136/bmj-2023-078378")
add("page2021prisma", "article", "PubMed 33782057", "PRISMA 2020 for the review",
    author="Page, Matthew J. and others", title="The {PRISMA} 2020 statement: an updated guideline for reporting systematic reviews",
    journal="BMJ", volume="372", year="2021", doi="10.1136/bmj.n71")


def bib(key, typ, f):
    lines = [f"@{typ}{{{key},"] + [f"  {k} = {{{v}}}," for k, v in f.items()]
    return "\n".join(lines) + "\n}\n"


os.makedirs(os.path.join(HERE, "..", "mlhc"), exist_ok=True)
with open(os.path.join(HERE, "..", "mlhc", "references.bib"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by paper/lit_review/build_bib.py; every entry verified 2026-11-28 (see citations_verified.csv)\n\n")
    fh.write("\n".join(bib(k, t, f) for k, t, _, _, f in R))
with open(os.path.join(HERE, "citations_verified.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["key", "year", "title", "verified_against", "cited_for"])
    for k, t, v, c, f in R:
        w.writerow([k, f["year"], f["title"].replace("{", "").replace("}", ""), v, c])
print(len(R), "entries")
assert len({k for k, *_ in R}) == len(R), "duplicate key"
