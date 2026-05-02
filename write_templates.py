import os

BASE_DIR = '/Users/mac/Desktop/coding/Onesto/onesto/templates'

base_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{% block meta_description %}Professional Export Company Services{% endblock %}">
    <title>{% block title %}Export Co{% endblock %} | Premium Exports</title>
    
    <!-- SEO Tags -->
    <link rel="canonical" href="{{ request.build_absolute_uri }}">
    <meta property="og:title" content="{% block og_title %}Export Co{% endblock %}">
    <meta property="og:description" content="{% block og_description %}Global export and trade services{% endblock %}">
    <meta property="og:url" content="{{ request.build_absolute_uri }}">
    
    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Bootstrap Icons -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
    
    <style>
        :root {
            --primary-accent: #0dcaf0; /* Light blue accent */
        }
        body {
            background-color: #ffffff; /* White background */
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        .text-accent { color: var(--primary-accent) !important; }
        .bg-accent { background-color: var(--primary-accent) !important; color: white; }
        .btn-accent { background-color: var(--primary-accent); color: white; border: none; }
        .btn-accent:hover { background-color: #0baccc; color: white; }
        main { flex: 1; }
    </style>
</head>
<body>

    <!-- Sticky Navbar -->
    <nav class="navbar navbar-expand-lg navbar-light bg-light border-bottom sticky-top py-3">
        <div class="container">
            <a class="navbar-brand fw-bold fs-3" href="{% url 'core:home' %}">
                <span class="text-accent">Global</span>Export
            </a>
            
            <!-- Mobile Offcanvas Toggle -->
            <button class="navbar-toggler border-0" type="button" data-bs-toggle="offcanvas" data-bs-target="#mobileMenu" aria-controls="mobileMenu">
                <span class="navbar-toggler-icon"></span>
            </button>
            
            <!-- Desktop Menu -->
            <div class="collapse navbar-collapse d-none d-lg-block">
                <ul class="navbar-nav ms-auto mb-2 mb-lg-0 fw-medium">
                    <li class="nav-item"><a class="nav-link px-3" href="{% url 'core:home' %}">Home</a></li>
                    <li class="nav-item"><a class="nav-link px-3" href="{% url 'core:about' %}">About</a></li>
                    <li class="nav-item"><a class="nav-link px-3" href="{% url 'services:services_list' %}">Services</a></li>
                </ul>
                <a href="{% url 'core:contact' %}" class="btn btn-accent px-4 py-2 ms-3 rounded-pill fw-bold shadow-sm">Contact Us</a>
            </div>
        </div>
    </nav>

    <!-- Mobile Offcanvas Menu (Right Side) -->
    <div class="offcanvas offcanvas-end" tabindex="-1" id="mobileMenu" aria-labelledby="mobileMenuLabel">
        <div class="offcanvas-header bg-light border-bottom">
            <h5 class="offcanvas-title fw-bold" id="mobileMenuLabel"><span class="text-accent">Global</span>Export</h5>
            <button type="button" class="btn-close text-reset" data-bs-dismiss="offcanvas" aria-label="Close"></button>
        </div>
        <div class="offcanvas-body">
            <ul class="navbar-nav fw-medium fs-5">
                <li class="nav-item mb-3"><a class="nav-link" href="{% url 'core:home' %}">Home</a></li>
                <li class="nav-item mb-3"><a class="nav-link" href="{% url 'core:about' %}">About</a></li>
                <li class="nav-item mb-3"><a class="nav-link" href="{% url 'services:services_list' %}">Services</a></li>
                <hr>
                <li class="nav-item mt-3"><a href="{% url 'core:contact' %}" class="btn btn-accent w-100 py-2 rounded-pill fw-bold">Contact Us</a></li>
            </ul>
        </div>
    </div>

    <!-- Messages -->
    {% if messages %}
    <div class="container mt-3">
        {% for message in messages %}
            <div class="alert alert-{{ message.tags }} alert-dismissible fade show" role="alert">
                {{ message }}
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        {% endfor %}
    </div>
    {% endif %}

    <!-- Main Content -->
    <main>
        {% block content %}{% endblock %}
    </main>

    <!-- Footer -->
    <footer class="bg-dark text-white py-5 mt-5">
        <div class="container">
            <div class="row g-4">
                <div class="col-lg-4 col-md-6">
                    <h5 class="fw-bold mb-3"><span class="text-accent">Global</span>Export</h5>
                    <p class="text-muted">Providing world-class export services, bridging the gap between local quality and global demand securely and swiftly.</p>
                </div>
                <div class="col-lg-4 col-md-6">
                    <h5 class="fw-bold mb-3">Quick Links</h5>
                    <ul class="list-unstyled">
                        <li class="mb-2"><a href="{% url 'core:home' %}" class="text-decoration-none text-muted">Home</a></li>
                        <li class="mb-2"><a href="{% url 'core:about' %}" class="text-decoration-none text-muted">About Us</a></li>
                        <li class="mb-2"><a href="{% url 'services:services_list' %}" class="text-decoration-none text-muted">Core Services</a></li>
                        <li class="mb-2"><a href="{% url 'core:contact' %}" class="text-decoration-none text-muted">Contact</a></li>
                    </ul>
                </div>
                <div class="col-lg-4 col-md-12">
                    <h5 class="fw-bold mb-3">Contact Info</h5>
                    <ul class="list-unstyled text-muted">
                        <li class="mb-2"><i class="bi bi-geo-alt-fill text-accent me-2"></i> 4/78B, 1ST FLOOR, UNITED TOWER, MARKET ROAD, RANDATHANI-676510</li>
                        <li class="mb-2"><i class="bi bi-envelope-fill text-accent me-2"></i> exim.onestoenterprises@gmail.com</li>
                        <li class="mb-2"><i class="bi bi-telephone-fill text-accent me-2"></i> +91 9495805092</li>
                    </ul>
                </div>
            </div>
            <div class="border-top border-secondary mt-4 pt-4 text-center text-muted">
                <small>&copy; 2026 GlobalExport. All rights reserved.</small>
            </div>
        </div>
    </footer>

    <!-- Bootstrap 5 JS Bundle (includes Popper) -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
    
    <!-- Organization Schema Markup -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "Organization",
      "name": "Global Export",
      "url": "{{ request.build_absolute_uri }}",
      "logo": "",
      "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+91-9495805092",
        "contactType": "customer service"
      }
    }
    </script>
</body>
</html>"""

index_html = """{% extends 'base.html' %}

{% block title %}Home{% endblock %}
{% block meta_description %}Your trusted partner in international trade and global exports.{% endblock %}

{% block content %}
<!-- Bootstrap Carousel -->
<div id="heroCarousel" class="carousel slide" data-bs-ride="carousel">
    <div class="carousel-indicators">
        <button type="button" data-bs-target="#heroCarousel" data-bs-slide-to="0" class="active" aria-current="true"></button>
        <button type="button" data-bs-target="#heroCarousel" data-bs-slide-to="1"></button>
    </div>
    <div class="carousel-inner">
        <!-- Slide 1 -->
        <div class="carousel-item active bg-light" style="min-height: 60vh; padding-top: 10vh;">
            <div class="container text-center py-5">
                <h1 class="display-3 fw-bold mb-4">Connecting You to the <span class="text-accent">World</span></h1>
                <p class="lead mb-5 text-muted mx-auto" style="max-width: 600px;">Seamless logistics, top-tier sourcing, and global trade solutions tailored for your business growth.</p>
                <a href="{% url 'services:services_list' %}" class="btn btn-accent px-5 py-3 rounded-pill fs-5 fw-bold shadow">Explore Services</a>
            </div>
        </div>
        <!-- Slide 2 -->
        <div class="carousel-item bg-light" style="min-height: 60vh; padding-top: 10vh;">
            <div class="container text-center py-5">
                <h1 class="display-3 fw-bold mb-4">Certified <span class="text-accent">Export Quality</span></h1>
                <p class="lead mb-5 text-muted mx-auto" style="max-width: 600px;">We guarantee compliance, rapid processing, and absolute security for every shipment globally.</p>
                <a href="{% url 'core:contact' %}" class="btn btn-outline-dark px-5 py-3 rounded-pill fs-5 fw-bold shadow-sm">Get a Quote</a>
            </div>
        </div>
    </div>
    <button class="carousel-control-prev" type="button" data-bs-target="#heroCarousel" data-bs-slide="prev">
        <span class="carousel-control-prev-icon bg-dark rounded-circle p-3" aria-hidden="true"></span>
        <span class="visually-hidden">Previous</span>
    </button>
    <button class="carousel-control-next" type="button" data-bs-target="#heroCarousel" data-bs-slide="next">
        <span class="carousel-control-next-icon bg-dark rounded-circle p-3" aria-hidden="true"></span>
        <span class="visually-hidden">Next</span>
    </button>
</div>

<!-- Features Section -->
<div class="container py-5 my-5">
    <div class="row g-4 text-center">
        <div class="col-md-4">
            <div class="p-4 shadow-sm rounded bg-white h-100 border">
                <i class="bi bi-globe display-4 text-accent mb-3 d-block"></i>
                <h3 class="h4 fw-bold">Global Reach</h3>
                <p class="text-muted">Exporting to over 50 countries with established routing grids.</p>
            </div>
        </div>
        <div class="col-md-4">
            <div class="p-4 shadow-sm rounded bg-white h-100 border">
                <i class="bi bi-shield-check display-4 text-accent mb-3 d-block"></i>
                <h3 class="h4 fw-bold">Secure Trade</h3>
                <p class="text-muted">Fully compliant with international customs and trading regulations.</p>
            </div>
        </div>
        <div class="col-md-4">
            <div class="p-4 shadow-sm rounded bg-white h-100 border">
                <i class="bi bi-lightning-charge display-4 text-accent mb-3 d-block"></i>
                <h3 class="h4 fw-bold">Fast Processing</h3>
                <p class="text-muted">Optimized logistics ensuring rapid transit and on-time delivery.</p>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""

about_html = """{% extends 'base.html' %}

{% block title %}About Us{% endblock %}

{% block content %}
<!-- Breadcrumb -->
<div class="bg-light py-3 border-bottom">
    <div class="container">
        <nav aria-label="breadcrumb">
            <ol class="breadcrumb mb-0">
                <li class="breadcrumb-item"><a href="{% url 'core:home' %}" class="text-decoration-none text-accent">Home</a></li>
                <li class="breadcrumb-item active" aria-current="page">About Us</li>
            </ol>
        </nav>
    </div>
</div>

<div class="container py-5">
    <div class="row align-items-center g-5">
        <div class="col-lg-6">
            <h1 class="display-5 fw-bold mb-4">Who <span class="text-accent">We Are</span></h1>
            <p class="lead text-muted">GlobalExport is a premier trading house dedicated to distributing high-quality locally produced goods to international markets.</p>
            <p class="text-muted">With over decades of combined experience in the logistics and international trade sector, our team ensures that producers connect seamlessly with foreign distributors.</p>
            <ul class="list-unstyled mt-4">
                <li class="mb-3"><i class="bi bi-check-circle-fill text-accent me-2"></i> ISO 9001 Certified Processes</li>
                <li class="mb-3"><i class="bi bi-check-circle-fill text-accent me-2"></i> Dedicated Customs Clearance Team</li>
                <li class="mb-3"><i class="bi bi-check-circle-fill text-accent me-2"></i> Multilingual Account Managers</li>
            </ul>
        </div>
        <div class="col-lg-6">
            <div class="bg-light p-5 rounded text-center shadow-sm border">
                <i class="bi bi-building display-1 text-secondary mb-3"></i>
                <h3 class="fw-bold">Headquarters in Business City</h3>
                <p class="text-muted mb-0">Operating from the heart of the commercial district to maintain close connections with major ports.</p>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""

contact_html = """{% extends 'base.html' %}

{% block title %}Contact Us{% endblock %}

{% block content %}
<div class="bg-light py-3 border-bottom">
    <div class="container">
        <nav aria-label="breadcrumb">
            <ol class="breadcrumb mb-0">
                <li class="breadcrumb-item"><a href="{% url 'core:home' %}" class="text-decoration-none text-accent">Home</a></li>
                <li class="breadcrumb-item active" aria-current="page">Contact Us</li>
            </ol>
        </nav>
    </div>
</div>

<div class="container py-5 my-4">
    <div class="row g-5">
        <div class="col-lg-6">
            <h1 class="fw-bold mb-4">Get In <span class="text-accent">Touch</span></h1>
            <p class="text-muted mb-5">Have a question about our export services or need a quick quote? Fill out the form and our team will get back to you within 24 hours.</p>
            
            <div class="card border-0 shadow-sm bg-light">
                <div class="card-body p-4">
                    <form method="post" action="{% url 'core:contact' %}">
                        {% csrf_token %}
                        <div class="mb-3">
                            <label class="form-label fw-bold">Name</label>
                            {{ form.name }}
                        </div>
                        <div class="mb-3">
                            <label class="form-label fw-bold">Email address</label>
                            {{ form.email }}
                        </div>
                        <div class="mb-3">
                            <label class="form-label fw-bold">Subject</label>
                            {{ form.subject }}
                        </div>
                        <div class="mb-4">
                            <label class="form-label fw-bold">Message</label>
                            {{ form.message }}
                        </div>
                        <button type="submit" class="btn btn-accent w-100 py-3 fw-bold fs-5 shadow">Send Message <i class="bi bi-send ms-2"></i></button>
                    </form>
                </div>
            </div>
        </div>
        
        <div class="col-lg-6">
            <div class="h-100 bg-dark text-white p-5 rounded shadow">
                <h3 class="fw-bold mb-4 text-accent">Direct Contact</h3>
                <p class="mb-5 text-light opacity-75">Prefer to reach out directly? Use any of the channels below.</p>
                
                <div class="d-flex align-items-center mb-4">
                    <div class="bg-accent rounded-circle p-3 me-4 d-inline-flex">
                        <i class="bi bi-telephone-fill fs-4 m-0"></i>
                    </div>
                    <div>
                        <h5 class="mb-1 fw-bold">Phone Number</h5>
                        <p class="mb-0 opacity-75">+91 9495805092</p>
                    </div>
                </div>
                
                <div class="d-flex align-items-center mb-4">
                    <div class="bg-accent rounded-circle p-3 me-4 d-inline-flex">
                        <i class="bi bi-envelope-fill fs-4 m-0"></i>
                    </div>
                    <div>
                        <h5 class="mb-1 fw-bold">Email Address</h5>
                        <p class="mb-0 opacity-75">exim.onestoenterprises@gmail.com</p>
                    </div>
                </div>
                
                <div class="d-flex align-items-center">
                    <div class="bg-accent rounded-circle p-3 me-4 d-inline-flex">
                        <i class="bi bi-geo-alt-fill fs-4 m-0"></i>
                    </div>
                    <div>
                        <h5 class="mb-1 fw-bold">Office Address</h5>
                        <p class="mb-0 opacity-75">4/78B, 1ST FLOOR, UNITED TOWER, MARKET ROAD, RANDATHANI-676510</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""

services_html = """{% extends 'base.html' %}

{% block title %}Our Services{% endblock %}

{% block content %}
<div class="bg-light py-5 text-center border-bottom">
    <div class="container">
        <h1 class="display-4 fw-bold">Expert <span class="text-accent">Export Services</span></h1>
        <p class="lead text-muted mx-auto" style="max-width: 700px;">Comprehensive solutions ranging from procurement and packaging to international freight logic and customs clearance.</p>
    </div>
</div>

<div class="container py-5 my-5">
    <div class="row g-4">
        {% for service in services %}
        <div class="col-lg-4 col-md-6">
            <div class="card h-100 shadow-sm border border-light">
                <div class="card-body p-4 text-center">
                    <div class="bg-light rounded-circle d-inline-flex p-3 mb-4">
                        <i class="bi bi-box-seam display-5 text-accent"></i>
                    </div>
                    <h3 class="card-title fw-bold h4">{{ service.title }}</h3>
                    <p class="card-text text-muted mb-4">{{ service.brief }}</p>
                    <a href="{{ service.get_absolute_url }}" class="btn btn-outline-dark px-4 rounded-pill">Learn More</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center py-5">
            <i class="bi bi-inboxes display-1 text-muted opacity-50 mb-3 block"></i>
            <h3 class="text-muted">No services added yet.</h3>
            <p>Please add services from the Django Admin panel.</p>
        </div>
        {% endfor %}
    </div>
</div>

<!-- Certifications (Optional Display) -->
{% if certifications %}
<div class="bg-light py-5 mb-5 border-top">
    <div class="container text-center">
        <h2 class="fw-bold mb-5">Our <span class="text-accent">Certifications</span></h2>
        <div class="row justify-content-center g-4">
            {% for cert in certifications %}
            <div class="col-md-3">
                <div class="p-3 bg-white border rounded shadow-sm">
                    <h5 class="mb-0 fw-bold">{{ cert.title }}</h5>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</div>
{% endif %}
{% endblock %}"""

service_detail_html = """{% extends 'base.html' %}

{% block title %}{{ service.title }} | Services{% endblock %}
{% block meta_description %}{{ service.meta_description|default:service.brief }}{% endblock %}

{% block content %}
<div class="bg-light py-3 border-bottom">
    <div class="container">
        <nav aria-label="breadcrumb">
            <ol class="breadcrumb mb-0">
                <li class="breadcrumb-item"><a href="{% url 'core:home' %}" class="text-decoration-none text-accent">Home</a></li>
                <li class="breadcrumb-item"><a href="{% url 'services:services_list' %}" class="text-decoration-none text-accent">Services</a></li>
                <li class="breadcrumb-item active" aria-current="page">{{ service.title }}</li>
            </ol>
        </nav>
    </div>
</div>

<div class="container py-5 my-4">
    <div class="row align-items-center">
        <div class="col-lg-8 mx-auto text-center">
            <h1 class="display-4 fw-bold mb-4">{{ service.title }}</h1>
            <p class="lead text-accent mb-5">{{ service.brief }}</p>
        </div>
    </div>
    
    <div class="row">
        <div class="col-lg-8 mx-auto">
            <div class="bg-white p-5 shadow-sm rounded border">
                {% if service.image %}
                    <!-- Optional Image display area if attached -->
                    <div class="mb-4 text-center">
                        <img src="{{ service.image.url }}" alt="{{ service.title }}" class="img-fluid rounded shadow-sm" style="max-height: 400px; width: auto;">
                    </div>
                {% endif %}
                
                <h3 class="fw-bold mb-3 border-bottom pb-2">Service Overview</h3>
                <div class="text-muted fs-5 lh-lg">
                    {{ service.description|linebreaks }}
                </div>
                
                <div class="mt-5 pt-4 border-top text-center">
                    <h4 class="fw-bold mb-3">Ready to engage this service?</h4>
                    <a href="{% url 'core:contact' %}?subject=Inquiry+about+{{ service.title|urlencode }}" class="btn btn-accent px-5 py-3 rounded-pill fw-bold shadow mt-2">Contact Us for Details</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""

robots_txt = """User-agent: *
Allow: /

Sitemap: {{ request.scheme }}://{{ request.get_host }}/sitemap.xml
"""

# Write all templates
with open(f'{BASE_DIR}/base.html', 'w') as f: f.write(base_html)
with open(f'{BASE_DIR}/core/index.html', 'w') as f: f.write(index_html)
with open(f'{BASE_DIR}/core/about.html', 'w') as f: f.write(about_html)
with open(f'{BASE_DIR}/core/contact.html', 'w') as f: f.write(contact_html)
with open(f'{BASE_DIR}/services/services.html', 'w') as f: f.write(services_html)
with open(f'{BASE_DIR}/services/service_detail.html', 'w') as f: f.write(service_detail_html)
with open(f'{BASE_DIR}/robots.txt', 'w') as f: f.write(robots_txt)

print("Templates generated successfully.")
