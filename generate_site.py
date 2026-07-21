from pathlib import Path
root=Path('/mnt/data/flor-github-website-fis')
nav=[('Home','index.html'),('Research','research.html'),('Framework','framework.html'),('Work Packages','work-packages.html'),('Applications','applications.html'),('Outputs','outputs.html'),('Team','team.html'),('Contact','contact.html')]

def layout(title, active, body, desc='FLOR research project'):
    links=''.join(f'<a {"class=\"active\" " if name==active else ""}href="{href}">{name}</a>' for name,href in nav)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="stylesheet" href="assets/css/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="institutional-strip" aria-label="Funding identity">
  <div class="institutional-strip-inner">
    <img src="assets/img/banner-fis-full.png" alt="Ministero dell'Università e della Ricerca, FIS, and FLOR logos">
    <div class="funding-note">Finanziato dal Ministero dell'Università e della Ricerca nell'ambito del Bando FIS 3</div>
  </div>
</div>
<header class="site-header">
  <nav class="navbar" aria-label="Main navigation">
    <a class="brand" href="index.html"><img src="assets/img/logo-flor.jpg" alt="FLOR logo"><span>FLOR</span></a>
    <div class="nav-links">{links}</div>
    <div class="mobile-note">Research project</div>
  </nav>
</header>
<main id="main">
{body}
</main>
<section class="compliance" aria-label="Institutional communication notice">
  <div class="compliance-inner">
    <img src="assets/img/banner-fis-full.png" alt="MUR, FIS and FLOR institutional signature">
    <p><strong>Comunicazione istituzionale.</strong> This website gives public information about the FLOR project, its aims, expected results and project outputs, and highlights the financial support received from the Ministero dell'Università e della Ricerca under FIS 3.</p>
  </div>
</section>
<footer class="footer">
  <div class="footer-inner">
    <div>© FLOR Project — Università degli Studi di Perugia</div>
    <div>Low-resolution data acquisition · One-bit measurements · Signal processing · <a href="contact.html">Contact</a></div>
  </div>
</footer>
</body>
</html>'''

home='''
<section class="hero">
  <div>
    <span class="badge">FIS 3 Advanced Grant · 60 months</span>
    <div class="eyebrow" style="margin-top:28px">A Framework for Low-Resolution Data Acquisition</div>
    <h1>Reliable information from one-bit and low-resolution measurements.</h1>
    <p class="lead">FLOR develops theory, tools, software and prototypes for extracting useful information from signals acquired with very few bits, including the extreme case of one-bit data acquisition.</p>
    <div class="hero-actions"><a class="button" href="framework.html">Explore FLORF</a><a class="button secondary" href="applications.html">View applications</a></div>
  </div>
  <aside class="hero-card">
    <div class="hero-logo"><img src="assets/img/logo-flor.jpg" alt="FLOR project logo"></div>
    <h3>Project identity</h3>
    <p>FLOR is a research project hosted by the Università degli Studi di Perugia and led by Paolo Carbone.</p>
    <div class="meta-grid"><div class="meta"><strong>Field</strong><span>Signal processing and measurement</span></div><div class="meta"><strong>Framework</strong><span>FLORF: LRDA/SBDA estimation</span></div></div>
  </aside>
</section>
<section class="section-soft"><div class="section-inner"><div class="section-head"><div class="eyebrow">Public description</div><h2>Purpose and expected results</h2><p class="lead">FLOR investigates how prior knowledge, quantized data and algorithms can work together when conventional high-resolution acquisition is too costly, power-hungry, or speed-limited.</p></div><div class="grid grid-3"><article class="card"><div class="card-icon">01</div><h3>Purpose</h3><p>Develop a structured framework for low-resolution and one-bit acquisition that links user information needs to feasible estimation procedures.</p></article><article class="card"><div class="card-icon">02</div><h3>Expected results</h3><p>New estimators, ready-to-use code, validation test cases, experimental prototypes, and dissemination material for the scientific and engineering community.</p></article><article class="card"><div class="card-icon">03</div><h3>Impact</h3><p>Enable low-power, low-complexity and high-speed measurement systems for battery monitoring, distributed sensing, RF acquisition and embedded applications.</p></article></div></div></section>
<section><div class="section-inner feature"><div><img src="assets/img/florf-diagram.svg" alt="FLORF five actor model diagram"></div><div><div class="eyebrow">FLORF framework</div><h2>The five-actor model</h2><p class="lead">FLORF organizes each measurement problem around information need, available data, prior knowledge, criterion and algorithm. This structure helps identify feasible solutions and warns users when assumptions or constraints are insufficient.</p><div class="hero-actions"><a class="button" href="framework.html">Learn more</a></div></div></div></section>
<section class="section-soft"><div class="section-inner"><div class="section-head"><div class="eyebrow">Project structure</div><h2>Work packages</h2><p>FLOR connects theoretical foundations, tools, libraries, applications, prototypes, management and dissemination.</p></div><img class="diagram" src="assets/img/work-packages.svg" alt="FLOR work packages diagram"></div></section>
<section><div class="section-inner"><div class="quote"><p>FLOR turns the loss created by severe quantization into a structured measurement problem.</p><img src="assets/img/logo-flor.jpg" alt="FLOR logo"></div></div></section>
'''

research='''
<section class="page-hero"><div class="eyebrow">Research</div><h1>Research vision</h1><p class="lead">FLOR addresses parameter estimation and information extraction from signals acquired using low-resolution or one-bit quantizers under realistic assumptions on signal models, noise, jitter, thresholds and hardware imperfections.</p></section>
<section class="section-soft"><div class="section-inner"><div class="section-head"><h2>Core research questions</h2><p>FLOR asks what information remains recoverable after severe quantization and how acquisition systems should be designed to preserve it.</p></div><div class="grid grid-3"><article class="card"><div class="card-icon">1</div><h3>Recoverable information</h3><p>Which information about the input signal can be recovered from low-resolution or one-bit quantized data?</p></article><article class="card"><div class="card-icon">2</div><h3>Necessary prior knowledge</h3><p>What amount of prior information is required to provide feasible and reliable measurement solutions?</p></article><article class="card"><div class="card-icon">3</div><h3>Acquisition design</h3><p>How should the data acquisition process be designed to preserve information at the low-resolution or one-bit quantizer output?</p></article></div></div></section>
<section><div class="section-inner grid grid-2"><article class="card"><h3>Scientific context</h3><p>Relevant literature is fragmented across signal processing, system identification, measurement science, communications engineering, radar signal processing and compressive sensing.</p></article><article class="card"><h3>FLOR contribution</h3><p>FLOR provides a structured framework connecting the user's information need with a suitable measurement and estimation solution under practical constraints.</p></article></div></section>
'''

framework='''
<section class="page-hero"><div class="eyebrow">FLORF framework</div><h1>The five-actor model</h1><p class="lead">FLORF is the user-oriented framework developed by FLOR to support low-resolution data acquisition and single-bit data acquisition.</p></section>
<section><div class="section-inner feature"><div><img src="assets/img/florf-diagram.svg" alt="FLORF five actor model diagram"></div><div><h2>From problem setup to solution</h2><p class="lead">The user defines the information need, available data, prior knowledge, criterion and algorithm. FLORF then supports the selection or development of a suitable estimator.</p></div></div></section>
<section class="section-soft"><div class="section-inner grid grid-5"><article class="card"><div class="card-icon">1</div><h3>Information need</h3><p>What must be estimated, detected, measured or classified.</p></article><article class="card"><div class="card-icon">2</div><h3>Available data</h3><p>The sequence of low-resolution or one-bit data points.</p></article><article class="card"><div class="card-icon">3</div><h3>Prior knowledge</h3><p>Known signal, sampling, quantizer, threshold, noise, jitter and hardware properties.</p></article><article class="card"><div class="card-icon">4</div><h3>Criterion</h3><p>The objective used to match data and prior knowledge to a solution.</p></article><article class="card"><div class="card-icon">5</div><h3>Algorithm</h3><p>The estimator or numerical procedure used to obtain the result.</p></article></div></section>
'''

wp='''
<section class="page-hero"><div class="eyebrow">Project structure</div><h1>Work packages</h1><p class="lead">FLOR is organized into five work packages connecting theory, implementation, validation, management and dissemination.</p></section>
<section><div class="section-inner"><img class="diagram" src="assets/img/work-packages.svg" alt="FLOR work packages diagram"></div></section>
<section class="section-soft"><div class="section-inner timeline"><article class="timeline-card"><div class="timeline-label">WP1</div><div><h3>Theoretical Foundations</h3><p>Mathematical tools, existing estimator library, new estimators, gap analysis and test-case library.</p><ul class="list"><li>Library of existing estimators and problem settings</li><li>List of missing estimators</li><li>Library of new estimators</li><li>Library of test cases</li></ul></div></article><article class="timeline-card"><div class="timeline-label">WP2</div><div><h3>Procedures, Tools, Libraries</h3><p>Ready-to-use high-level and low-level software tools and the user-centered FLORF framework.</p></div></article><article class="timeline-card"><div class="timeline-label">WP3</div><div><h3>Applications and Experiments</h3><p>Cross-domain applications and experimental prototypes to validate FLORF in practical settings.</p></div></article><article class="timeline-card"><div class="timeline-label">WP4</div><div><h3>Project and Risk Management</h3><p>Progress monitoring, resource management, risk control and project reporting.</p></div></article><article class="timeline-card"><div class="timeline-label">WP5</div><div><h3>Report, Dissemination, Exploitation</h3><p>Communication of results to academic, practitioner and public audiences.</p></div></article></div></section>
'''

apps='''
<section class="page-hero"><div class="eyebrow">Applications</div><h1>Application areas</h1><p class="lead">FLOR targets domains where power consumption, acquisition speed, hardware complexity and measurement reliability are critical constraints.</p></section>
<section class="section-soft"><div class="section-inner grid grid-2"><article class="card"><div class="card-icon">B</div><h3>Battery monitoring</h3><p>Low-complexity measurement approaches for battery state-of-health and state-of-charge estimation, including one-bit electrochemical impedance spectroscopy scenarios.</p></article><article class="card"><div class="card-icon">D</div><h3>Distributed sensing</h3><p>Energy-aware acquisition strategies for smart cities, smart factories, IoT systems, space applications and large sensing infrastructures.</p></article><article class="card"><div class="card-icon">RF</div><h3>RF and high-speed acquisition</h3><p>One-bit and low-resolution approaches for high-bandwidth signal processing where conventional acquisition is costly or speed-limited.</p></article><article class="card"><div class="card-icon">E</div><h3>Embedded systems</h3><p>Low-level software libraries and simple front-ends for microcontroller-based and embedded measurement systems.</p></article></div></section>
'''

outputs='''
<section class="page-hero"><div class="eyebrow">Outputs</div><h1>Project outputs</h1><p class="lead">This page will collect project publications, software libraries, datasets, test cases, deliverables, reports and experimental prototypes.</p></section>
<section class="section-soft"><div class="section-inner grid grid-2"><article class="output-card"><div class="output-symbol">P</div><div><h3>Publications</h3><p>Peer-reviewed articles, conference papers and technical reports. Coming soon.</p></div></article><article class="output-card"><div class="output-symbol">C</div><div><h3>Software libraries</h3><p>Implementations in Matlab, Python, R, C and C++. Coming soon.</p></div></article><article class="output-card"><div class="output-symbol">T</div><div><h3>Test cases</h3><p>Libraries for validating estimators and benchmarking methods. Coming soon.</p></div></article><article class="output-card"><div class="output-symbol">D</div><div><h3>Deliverables</h3><p>Project reports, dissemination material and exploitation outputs. Coming soon.</p></div></article><article class="output-card"><div class="output-symbol">E</div><div><h3>Experimental prototypes</h3><p>Lab-level systems for testing the feasibility of FLORF. Coming soon.</p></div></article><article class="output-card"><div class="output-symbol">N</div><div><h3>News and events</h3><p>Talks, workshops, software releases and milestones. Coming soon.</p></div></article></div></section>
'''

team='''
<section class="page-hero"><div class="eyebrow">Team</div><h1>Project leadership</h1><p class="lead">FLOR is led by Paolo Carbone at the Università degli Studi di Perugia.</p></section>
<section><div class="section-inner"><article class="team-card"><img class="avatar" src="assets/img/logo-flor.jpg" alt="FLOR logo"><div><h3>Paolo Carbone</h3><p><strong>Principal Investigator</strong></p><p>Full Professor, Università degli Studi di Perugia</p><p>Research areas include instrumentation and measurement, signal processing, low-resolution data acquisition, quantized data processing and one-bit measurement systems.</p></div></article></div></section>
<section class="section-soft"><div class="section-inner grid grid-3"><article class="card"><h3>Research staff</h3><p>Add researchers, project contributors and technical staff here.</p></article><article class="card"><h3>PhD students</h3><p>Add doctoral researchers and their research topics here.</p></article><article class="card"><h3>Collaborators</h3><p>Add national and international collaborators and partner institutions here.</p></article></div></section>
'''

contact='''
<section class="page-hero"><div class="eyebrow">Contact</div><h1>Get in touch</h1><p class="lead">For information about FLOR, collaborations, publications, software tools or dissemination activities, please contact the project team.</p></section>
<section><div class="section-inner"><div class="contact-box"><div><h2>FLOR Project</h2><p>Università degli Studi di Perugia</p><p>Low-resolution data acquisition · One-bit measurements · Signal processing</p><p>Project acronym: FLOR</p></div><div><h3>Principal Investigator</h3><p>Paolo Carbone</p><p>Università degli Studi di Perugia</p><p>Email: <a href="mailto:paolo.carbone@unipg.it">paolo.carbone@unipg.it</a></p></div></div></div></section>
'''

pages={
'index.html':('FLOR | A Framework for Low-Resolution Data Acquisition','Home',home),
'research.html':('Research | FLOR','Research',research),
'framework.html':('Framework | FLOR','Framework',framework),
'work-packages.html':('Work Packages | FLOR','Work Packages',wp),
'applications.html':('Applications | FLOR','Applications',apps),
'outputs.html':('Outputs | FLOR','Outputs',outputs),
'team.html':('Team | FLOR','Team',team),
'contact.html':('Contact | FLOR','Contact',contact),
}
for fname,(title,active,body) in pages.items():
    (root/fname).write_text(layout(title,active,body),encoding='utf-8')
(root/'README.md').write_text('''# FLOR FIS-compliant GitHub Pages website\n\nThis static website uses the FLOR logo and the MUR/FIS institutional signature provided in the communication materials.\n\n## Publish on GitHub Pages\n\n1. Create a GitHub repository.\n2. Upload all files in this folder, keeping `index.html` in the repository root.\n3. Go to Settings -> Pages.\n4. Select Deploy from a branch, branch `main`, folder `/root`.\n5. Save and wait for GitHub Pages to publish.\n\n## Local preview\n\n```bash\npython -m http.server 8000\n```\n\nOpen `http://localhost:8000`.\n\n## Editing\n\n- Website text: edit the `.html` files.\n- Visual identity and layout: edit `assets/css/styles.css`.\n- Project logo: replace `assets/img/logo-flor.jpg`.\n- Institutional banner: replace `assets/img/banner-fis-full.png`.\n''',encoding='utf-8')
(root/'.nojekyll').write_text('',encoding='utf-8')
