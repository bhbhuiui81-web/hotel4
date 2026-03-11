# Create all pages

pages = {
    'pages/services.html': '''<!DOCTYPE html>
<html lang="ar">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>الخدمات - Loving Homes</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;600;700;900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../css/style.css">
</head>
<body>
    <header>
        <div class="container">
            <nav class="navbar">
                <div class="navbar-brand">
                    <h1>🐾 Loving Homes</h1>
                </div>
                <ul class="nav-menu">
                    <li><a href="../index.html">الرئيسية</a></li>
                    <li><a href="services.html">الخدمات</a></li>
                    <li><a href="pricing.html">الأسعار</a></li>
                    <li><a href="about.html">من نحن</a></li>
                    <li><a href="testimonials.html">آراء العملاء</a></li>
                    <li><a href="faq.html">الأسئلة الشائعة</a></li>
                    <li><a href="contact.html">اتصل بنا</a></li>
                    <li><a href="booking.html" class="btn-book">احجز الآن</a></li>
                </ul>
                <div class="hamburger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </nav>
        </div>
    </header>

    <section class="services" style="padding: 100px 0;">
        <div class="container">
            <h2 class="section-title">خدماتنا الشاملة</h2>
            <p class="section-subtitle">نقدم مجموعة متكاملة من الخدمات المتخصصة لحيوانك الأليف</p>
            <div class="services-grid">
                <div class="service-card">
                    <div class="service-image">
                        <img src="https://images.unsplash.com/photo-1558788353-f76d92427f16?w=400&h=300&fit=crop" alt="الطعام والمنتجع">
                    </div>
                    <div class="service-content">
                        <h3><span class="service-icon">🍖</span> الطعام والمنتجع الفاخر</h3>
                        <p>نقدم وجبات صحية ومتوازنة مع خيارات غذائية خاصة لكل حيوان. فريقنا يراقب الصحة الغذائية بعناية فائقة.</p>
                        <ul class="service-features">
                            <li>وجبات عالية الجودة من أفضل المصادر</li>
                            <li>خيارات غذائية خاصة للحيوانات الحساسة</li>
                            <li>مراقبة صحية دقيقة ومستمرة</li>
                            <li>وجبات مخصصة حسب احتياجات كل حيوان</li>
                        </ul>
                    </div>
                </div>
                <div class="service-card">
                    <div class="service-image">
                        <img src="https://images.unsplash.com/photo-1552053831-71594a27c62d?w=400&h=300&fit=crop" alt="الغرف المجهزة">
                    </div>
                    <div class="service-content">
                        <h3><span class="service-icon">🛏️</span> غرف مجهزة بالكامل</h3>
                        <p>غرف فسيحة ومريحة مع جميع الراحيات الحديثة. كل غرفة مصممة لتوفير أقصى درجات الراحة والأمان.</p>
                        <ul class="service-features">
                            <li>غرف فسيحة ومريحة جداً</li>
                            <li>تكييف وتدفئة حسب الموسم</li>
                            <li>نظافة يومية شاملة</li>
                            <li>إضاءة طبيعية وتهوية ممتازة</li>
                        </ul>
                    </div>
                </div>
                <div class="service-card">
                    <div class="service-image">
                        <img src="https://images.unsplash.com/photo-1552053831-71594a27c62d?w=400&h=300&fit=crop" alt="خدمة التوصيل">
                    </div>
                    <div class="service-content">
                        <h3><span class="service-icon">🚗</span> خدمة التوصيل الآمنة</h3>
                        <p>توصيل آمن وموثوق من منزلك إلى فندقنا والعكس. سائقونا مدربون على التعامل مع الحيوانات الأليفة.</p>
                        <ul class="service-features">
                            <li>توصيل آمن وموثوق</li>
                            <li>مراقبة مستمرة أثناء النقل</li>
                            <li>سائقين مدربين ومتخصصين</li>
                            <li>مركبات مجهزة بشكل خاص</li>
                        </ul>
                    </div>
                </div>
                <div class="service-card">
                    <div class="service-image">
                        <img src="https://images.unsplash.com/photo-1633722715463-d30628cff756?w=400&h=300&fit=crop" alt="المراعي الخارجية">
                    </div>
                    <div class="service-content">
                        <h3><span class="service-icon">🌳</span> مراعي خارجية آمنة</h3>
                        <p>مساحات خضراء واسعة وآمنة للعب واللهو. كل المراعي محاطة بأنظمة أمان متقدمة.</p>
                        <ul class="service-features">
                            <li>مساحات خضراء واسعة وآمنة</li>
                            <li>أنظمة أمان متقدمة وحديثة</li>
                            <li>إشراف مستمر من الفريق</li>
                            <li>مسطحات خضراء طبيعية</li>
                        </ul>
                    </div>
                </div>
                <div class="service-card">
                    <div class="service-image">
                        <img src="https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=400&h=300&fit=crop" alt="خدمات بيطرية">
                    </div>
                    <div class="service-content">
                        <h3><span class="service-icon">⚕️</span> خدمات بيطرية 24/7</h3>
                        <p>فحوصات طبية دورية وخدمات طوارئ متاحة على مدار الساعة. أطباء متخصصين وذوو خبرة عالية.</p>
                        <ul class="service-features">
                            <li>فحوصات طبية دورية</li>
                            <li>خدمات طوارئ متاحة دائماً</li>
                            <li>أطباء بيطريين متخصصين</li>
                            <li>معدات طبية حديثة</li>
                        </ul>
                    </div>
                </div>
                <div class="service-card">
                    <div class="service-image">
                        <img src="https://images.unsplash.com/photo-1633722715463-d30628cff756?w=400&h=300&fit=crop" alt="المراقبة والتحديثات">
                    </div>
                    <div class="service-content">
                        <h3><span class="service-icon">📱</span> مراقبة وتحديثات يومية</h3>
                        <p>صور وفيديوهات يومية لحيوانك الأليف. تحديثات منتظمة تبقيك مطمئناً على سلامة حيوانك.</p>
                        <ul class="service-features">
                            <li>صور يومية عالية الجودة</li>
                            <li>تحديثات فيديو منتظمة</li>
                            <li>تقارير مفصلة عن الحالة</li>
                            <li>تطبيق خاص للمتابعة</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section class="cta-section">
        <div class="container">
            <h2>جاهز لاختيار الخدمة المناسبة؟</h2>
            <p>احجز الآن واستمتع بأفضل الخدمات</p>
            <div class="cta-buttons">
                <button class="cta-btn cta-btn-primary" onclick="window.location.href='booking.html'">احجز الآن</button>
            </div>
        </div>
    </section>

    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>عن Loving Homes</h3>
                    <p>نحن متخصصون في توفير أفضل الرعاية لحيوانك الأليف.</p>
                </div>
                <div class="footer-section">
                    <h3>الخدمات</h3>
                    <ul>
                        <li><a href="services.html">الخدمات</a></li>
                        <li><a href="pricing.html">الأسعار</a></li>
                        <li><a href="booking.html">الحجز</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>معلومات</h3>
                    <ul>
                        <li><a href="about.html">من نحن</a></li>
                        <li><a href="testimonials.html">آراء العملاء</a></li>
                        <li><a href="contact.html">اتصل بنا</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>تواصل معنا</h3>
                    <p>📞 +966 50 123 4567</p>
                    <p>📧 info@loving-homes.com</p>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 Loving Homes. جميع الحقوق محفوظة.</p>
            </div>
        </div>
    </footer>

    <script src="../js/script.js"></script>
</body>
</html>
''',
    'pages/pricing.html': '''<!DOCTYPE html>
<html lang="ar">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>الأسعار والحزم - Loving Homes</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;600;700;900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../css/style.css">
</head>
<body>
    <header>
        <div class="container">
            <nav class="navbar">
                <div class="navbar-brand">
                    <h1>🐾 Loving Homes</h1>
                </div>
                <ul class="nav-menu">
                    <li><a href="../index.html">الرئيسية</a></li>
                    <li><a href="services.html">الخدمات</a></li>
                    <li><a href="pricing.html">الأسعار</a></li>
                    <li><a href="about.html">من نحن</a></li>
                    <li><a href="testimonials.html">آراء العملاء</a></li>
                    <li><a href="faq.html">الأسئلة الشائعة</a></li>
                    <li><a href="contact.html">اتصل بنا</a></li>
                    <li><a href="booking.html" class="btn-book">احجز الآن</a></li>
                </ul>
                <div class="hamburger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </nav>
        </div>
    </header>

    <section class="pricing" style="padding: 100px 0;">
        <div class="container">
            <div class="pricing-intro">
                <h2>حزمنا والأسعار</h2>
                <p>اختر الحزمة المناسبة لحيوانك الأليف</p>
            </div>

            <div class="pricing-cards">
                <div class="pricing-card">
                    <div class="pricing-header">
                        <h3>حزمة اليوم</h3>
                        <p>الرعاية اليومية أثناء العمل</p>
                    </div>
                    <div class="pricing-body">
                        <div class="price"><span class="price-currency">HKD</span> 250</div>
                        <div class="price-period">لليوم الواحد</div>
                        <ul class="features-list">
                            <li>رعاية يومية كاملة</li>
                            <li>وجبات صحية</li>
                            <li>مراعي خارجية</li>
                            <li>صور يومية</li>
                            <li>إشراف مستمر</li>
                        </ul>
                        <button class="pricing-btn" onclick="window.location.href='booking.html'">احجز الآن</button>
                    </div>
                </div>

                <div class="pricing-card featured">
                    <div class="pricing-header">
                        <h3>الحزمة الكلاسيكية</h3>
                        <p>الحزمة الأساسية الشاملة</p>
                    </div>
                    <div class="pricing-body">
                        <div class="price"><span class="price-currency">HKD</span> 450</div>
                        <div class="price-period">لليوم الواحد</div>
                        <ul class="features-list">
                            <li>رعاية شاملة 24/7</li>
                            <li>وجبات فاخرة</li>
                            <li>غرفة مريحة</li>
                            <li>خدمات طبية</li>
                            <li>تحديثات يومية</li>
                            <li>توصيل مجاني</li>
                        </ul>
                        <button class="pricing-btn" onclick="window.location.href='booking.html'">احجز الآن</button>
                    </div>
                </div>

                <div class="pricing-card">
                    <div class="pricing-header">
                        <h3>الحزمة المميزة</h3>
                        <p>الخدمات الكاملة والفاخرة</p>
                    </div>
                    <div class="pricing-body">
                        <div class="price"><span class="price-currency">HKD</span> 750</div>
                        <div class="price-period">لليوم الواحد</div>
                        <ul class="features-list">
                            <li>رعاية فاخرة 24/7</li>
                            <li>وجبات مخصصة</li>
                            <li>غرفة فاخرة</li>
                            <li>خدمات بيطرية كاملة</li>
                            <li>تحديثات فيديو</li>
                            <li>توصيل وتسليم شخصي</li>
                            <li>خدمات إضافية</li>
                        </ul>
                        <button class="pricing-btn" onclick="window.location.href='booking.html'">احجز الآن</button>
                    </div>
                </div>
            </div>

            <div class="custom-packages">
                <h3>حزم مخصصة</h3>
                <p>هل تحتاج إلى خدمات خاصة؟ نحن نقدم حزم مخصصة حسب احتياجات حيوانك</p>
                <div class="custom-grid">
                    <div class="custom-card">
                        <div class="custom-label">خاص</div>
                        <h4>الرعايات الغذائية الخاصة</h4>
                        <p>وجبات مخصصة للحيوانات الحساسة أو التي تحتاج رعاية غذائية خاصة</p>
                        <a href="contact.html" class="custom-link">اتصل بنا →</a>
                    </div>
                    <div class="custom-card">
                        <div class="custom-label">خاص</div>
                        <h4>احتياجات خاصة</h4>
                        <p>رعاية متخصصة للحيوانات الكبيرة في السن أو التي تحتاج رعاية خاصة</p>
                        <a href="contact.html" class="custom-link">اتصل بنا →</a>
                    </div>
                    <div class="custom-card">
                        <div class="custom-label">خاص</div>
                        <h4>خدمات إضافية</h4>
                        <p>خدمات إضافية مثل التدريب والعناية بالفرو والخدمات الأخرى</p>
                        <a href="contact.html" class="custom-link">اتصل بنا →</a>
                    </div>
                </div>
            </div>

            <div class="additional-services">
                <h3>خدمات إضافية</h3>
                <p>خدمات إضافية يمكنك إضافتها إلى أي حزمة</p>
                <div class="service-item">
                    <span class="service-item-name">حمام وعناية بالفرو</span>
                    <span class="service-item-price">HKD 150</span>
                </div>
                <div class="service-item">
                    <span class="service-item-name">جلسة تدريب</span>
                    <span class="service-item-price">HKD 200</span>
                </div>
                <div class="service-item">
                    <span class="service-item-name">فحص طبي شامل</span>
                    <span class="service-item-price">HKD 300</span>
                </div>
                <div class="service-item">
                    <span class="service-item-name">توصيل خاص</span>
                    <span class="service-item-price">HKD 100</span>
                </div>
            </div>
        </div>
    </section>

    <section class="cta-section">
        <div class="container">
            <h2>اختر الحزمة المناسبة لحيوانك الآن</h2>
            <p>احجز الآن واستمتع بأفضل الخدمات</p>
            <div class="cta-buttons">
                <button class="cta-btn cta-btn-primary" onclick="window.location.href='booking.html'">احجز الآن</button>
            </div>
        </div>
    </section>

    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>عن Loving Homes</h3>
                    <p>نحن متخصصون في توفير أفضل الرعاية لحيوانك الأليف.</p>
                </div>
                <div class="footer-section">
                    <h3>الخدمات</h3>
                    <ul>
                        <li><a href="services.html">الخدمات</a></li>
                        <li><a href="pricing.html">الأسعار</a></li>
                        <li><a href="booking.html">الحجز</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>معلومات</h3>
                    <ul>
                        <li><a href="about.html">من نحن</a></li>
                        <li><a href="testimonials.html">آراء العملاء</a></li>
                        <li><a href="contact.html">اتصل بنا</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>تواصل معنا</h3>
                    <p>📞 +966 50 123 4567</p>
                    <p>📧 info@loving-homes.com</p>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 Loving Homes. جميع الحقوق محفوظة.</p>
            </div>
        </div>
    </footer>

    <script src="../js/script.js"></script>
</body>
</html>
''',
}

for filename, content in pages.items():
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ تم إنشاء {filename}")
