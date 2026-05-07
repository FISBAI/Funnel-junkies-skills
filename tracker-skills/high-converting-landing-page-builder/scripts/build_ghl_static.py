#!/usr/bin/env python3
"""
build_ghl_static.py
-------------------
Generates a GHL-compatible pure static HTML landing page for the
Funnel Junkies 3-Day Challenge (or any similar event/challenge page).

Usage:
    python build_ghl_static.py --output /home/ubuntu/output_GHL.html

The output is a single self-contained HTML file with all CSS and vanilla JS
inlined. No React, no build tools, no external dependencies except Google
Fonts CDN and any CDN-hosted video/image URLs.

All CTA buttons use the placeholder "CHECKOUT_URL" — replace with the actual
GHL order form URL before pasting into GHL.
"""

import argparse
import os
from datetime import datetime

def build_html(output_path: str) -> None:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Funnel Junkies 3-Day Online Business Blueprint</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Source+Sans+3:wght@400;500;600&display=swap" rel="stylesheet" />
<style>
/* ============================================================
   DESIGN SYSTEM — Premium Blueprint
   Navy #0F1729 | Gold #F5C518 | Dark card #1a2540
   Oswald headlines | Source Sans 3 body
   ============================================================ */
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --navy:#0F1729;--navy-card:#1a2540;--navy-light:#243050;
  --gold:#F5C518;--gold-dark:#d4a800;
  --red:#DC2626;--white:#ffffff;--muted:#94a3b8;
  --font-head:'Oswald',sans-serif;--font-body:'Source Sans 3',sans-serif;
}
html{scroll-behavior:smooth}
body{background:var(--navy);color:var(--white);font-family:var(--font-body);font-size:16px;line-height:1.6;overflow-x:hidden}
a{color:inherit;text-decoration:none}
img{max-width:100%;display:block}

/* Scroll progress bar */
#progress-bar{position:fixed;top:0;left:0;height:3px;width:0%;background:var(--gold);z-index:9999;transition:width 0.1s linear;box-shadow:0 0 8px var(--gold)}

/* Scarcity top bar */
#scarcity-bar{background:var(--red);color:#fff;text-align:center;padding:10px 16px;font-size:14px;font-weight:600;letter-spacing:0.02em;position:sticky;top:3px;z-index:900}
#scarcity-bar span.dot{display:inline-block;width:8px;height:8px;background:#fff;border-radius:50%;margin-right:6px;animation:pulse 1.5s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:0.4}}

/* Sticky header */
#sticky-header{position:fixed;top:0;left:0;right:0;background:rgba(15,23,41,0.95);backdrop-filter:blur(8px);border-bottom:1px solid rgba(245,197,24,0.2);padding:10px 24px;display:flex;align-items:center;justify-content:space-between;z-index:800;transform:translateY(-100%);transition:transform 0.3s ease;gap:16px}
#sticky-header.visible{transform:translateY(0)}
#sticky-header .logo{font-family:var(--font-head);font-size:18px;font-weight:700;color:var(--gold)}
#sticky-mini-countdown{display:flex;gap:8px;font-family:var(--font-head);font-size:14px;font-weight:600}
#sticky-mini-countdown span{background:var(--navy-card);padding:4px 8px;border-radius:4px;min-width:36px;text-align:center}
#sticky-cta{background:var(--gold);color:var(--navy);font-family:var(--font-head);font-size:14px;font-weight:700;padding:8px 20px;border:none;border-radius:4px;cursor:pointer;white-space:nowrap;text-transform:uppercase;letter-spacing:0.05em}
#sticky-cta:hover{background:var(--gold-dark)}

/* Hero */
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px 24px 80px;background:linear-gradient(135deg,#0a1020 0%,var(--navy) 50%,#0d1a35 100%);position:relative;overflow:hidden}
.hero::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(245,197,24,0.08) 0%,transparent 70%);pointer-events:none}
.hero-badge{display:inline-flex;align-items:center;gap:8px;background:rgba(245,197,24,0.1);border:1px solid rgba(245,197,24,0.3);color:var(--gold);padding:8px 20px;border-radius:100px;font-size:14px;font-weight:600;letter-spacing:0.05em;text-transform:uppercase;margin-bottom:28px}
.hero h1{font-family:var(--font-head);font-size:clamp(2.4rem,6vw,4.5rem);font-weight:700;line-height:1.1;text-transform:uppercase;letter-spacing:0.02em;max-width:900px;margin-bottom:20px}
.hero h1 em{color:var(--gold);font-style:normal}
.hero-sub{font-size:clamp(1rem,2vw,1.25rem);color:#cbd5e1;max-width:640px;margin-bottom:28px}
.hero-sub strong{color:#fff}
.stars-line{display:flex;align-items:center;justify-content:center;gap:10px;margin-bottom:32px;font-size:14px;color:var(--muted)}
.stars-line .stars{color:var(--gold);font-size:18px;letter-spacing:2px}
.stars-line strong{color:#fff}

/* Countdown */
.countdown-box{background:rgba(26,37,64,0.8);border:1px solid rgba(245,197,24,0.2);border-radius:12px;padding:20px 32px;margin-bottom:28px;display:inline-block}
.countdown-label{font-size:12px;text-transform:uppercase;letter-spacing:0.1em;color:var(--gold);margin-bottom:12px;display:flex;align-items:center;gap:6px}
.countdown-digits{display:flex;gap:12px;align-items:center}
.countdown-unit{text-align:center}
.countdown-unit .num{font-family:var(--font-head);font-size:clamp(2rem,5vw,3rem);font-weight:700;color:#fff;line-height:1;display:block}
.countdown-unit .lbl{font-size:11px;text-transform:uppercase;letter-spacing:0.1em;color:var(--muted);margin-top:4px;display:block}
.countdown-sep{font-family:var(--font-head);font-size:2rem;color:var(--gold);margin-top:-8px}

/* Scarcity progress */
.scarcity-wrap{width:100%;max-width:480px;margin:0 auto 28px}
.scarcity-text{display:flex;justify-content:space-between;font-size:13px;color:var(--muted);margin-bottom:8px}
.scarcity-text strong{color:#fff}
.progress-track{background:rgba(255,255,255,0.1);border-radius:100px;height:8px;overflow:hidden}
.progress-fill{height:100%;border-radius:100px;background:linear-gradient(90deg,var(--gold-dark),var(--gold));width:71%;transition:width 1s ease}

/* CTA button */
.cta-btn{display:inline-flex;align-items:center;gap:8px;background:var(--gold);color:var(--navy);font-family:var(--font-head);font-size:clamp(1rem,2vw,1.2rem);font-weight:700;padding:18px 40px;border-radius:6px;text-transform:uppercase;letter-spacing:0.05em;border:none;cursor:pointer;animation:glow 2s ease-in-out infinite;transition:transform 0.2s,background 0.2s}
.cta-btn:hover{background:var(--gold-dark);transform:translateY(-2px)}
@keyframes glow{0%,100%{box-shadow:0 0 20px rgba(245,197,24,0.4)}50%{box-shadow:0 0 40px rgba(245,197,24,0.7)}}
.cta-trust{font-size:13px;color:var(--muted);margin-top:12px}
.cta-trust span{margin:0 8px}

/* Event details strip */
.event-strip{display:flex;flex-wrap:wrap;justify-content:center;gap:24px;margin-top:36px;padding-top:32px;border-top:1px solid rgba(255,255,255,0.08)}
.event-item{display:flex;align-items:center;gap:8px;font-size:14px;color:#94a3b8}
.event-item .icon{font-size:18px}
.event-item strong{color:#fff}

/* Sections */
section{padding:80px 24px}
.container{max-width:1100px;margin:0 auto}
.section-tag{display:inline-block;background:rgba(245,197,24,0.1);border:1px solid rgba(245,197,24,0.3);color:var(--gold);padding:6px 16px;border-radius:100px;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:16px}
.section-title{font-family:var(--font-head);font-size:clamp(1.8rem,4vw,3rem);font-weight:700;text-transform:uppercase;letter-spacing:0.02em;margin-bottom:12px}
.section-sub{color:var(--muted);font-size:1.05rem;max-width:600px;margin:0 auto 48px}
.text-center{text-align:center}

/* Pain points */
.pain-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px;margin-top:48px}
.pain-card{background:var(--navy-card);border:1px solid rgba(255,255,255,0.06);border-radius:12px;padding:28px;transition:border-color 0.2s,transform 0.2s}
.pain-card:hover{border-color:rgba(245,197,24,0.3);transform:translateY(-4px)}
.pain-card .icon{font-size:32px;margin-bottom:16px}
.pain-card h3{font-family:var(--font-head);font-size:1.2rem;font-weight:600;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:10px;color:var(--gold)}
.pain-card p{color:var(--muted);font-size:0.95rem;line-height:1.6}

/* Schedule */
.schedule-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin-top:48px}
.schedule-card{background:var(--navy-card);border:1px solid rgba(255,255,255,0.06);border-radius:12px;padding:28px;position:relative;overflow:hidden}
.schedule-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--gold-dark),var(--gold))}
.night-label{font-size:12px;text-transform:uppercase;letter-spacing:0.1em;color:var(--gold);font-weight:700;margin-bottom:8px}
.schedule-card h3{font-family:var(--font-head);font-size:1.3rem;font-weight:700;text-transform:uppercase;margin-bottom:16px}
.schedule-card ul{list-style:none;padding:0}
.schedule-card ul li{padding:6px 0;color:var(--muted);font-size:0.95rem;display:flex;align-items:flex-start;gap:8px}
.schedule-card ul li::before{content:'✓';color:var(--gold);font-weight:700;flex-shrink:0;margin-top:1px}

/* Objection crusher */
.objection-list{max-width:760px;margin:48px auto 0}
.objection-item{border:1px solid rgba(255,255,255,0.08);border-radius:8px;margin-bottom:12px;overflow:hidden}
.objection-q{width:100%;background:var(--navy-card);border:none;color:#fff;font-family:var(--font-body);font-size:1rem;font-weight:600;padding:20px 24px;text-align:left;cursor:pointer;display:flex;justify-content:space-between;align-items:center;transition:background 0.2s}
.objection-q:hover{background:var(--navy-light)}
.objection-q .arrow{color:var(--gold);font-size:20px;transition:transform 0.3s;flex-shrink:0}
.objection-q.open .arrow{transform:rotate(45deg)}
.objection-a{display:none;padding:0 24px 20px;color:var(--muted);line-height:1.7;font-size:0.95rem}
.objection-a.open{display:block}

/* Calculator */
.calc-box{background:var(--navy-card);border:1px solid rgba(245,197,24,0.2);border-radius:16px;padding:40px;max-width:720px;margin:48px auto 0}
.slider-group{margin-bottom:28px}
.slider-label{display:flex;justify-content:space-between;font-size:14px;margin-bottom:10px}
.slider-label span{color:var(--muted)}
.slider-label strong{color:var(--gold)}
input[type=range]{width:100%;-webkit-appearance:none;height:6px;border-radius:100px;background:rgba(255,255,255,0.1);outline:none}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;border-radius:50%;background:var(--gold);cursor:pointer;box-shadow:0 0 8px rgba(245,197,24,0.5)}
.calc-results{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px}
.calc-result{background:rgba(245,197,24,0.05);border:1px solid rgba(245,197,24,0.15);border-radius:10px;padding:20px;text-align:center}
.calc-result .amount{font-family:var(--font-head);font-size:1.8rem;font-weight:700;color:var(--gold);display:block}
.calc-result .label{font-size:12px;text-transform:uppercase;letter-spacing:0.08em;color:var(--muted);margin-top:4px;display:block}
.calc-roi{text-align:center;margin-top:20px;font-size:0.95rem;color:var(--muted)}
.calc-roi strong{color:var(--gold)}

/* Testimonials */
.stats-bar{display:flex;flex-wrap:wrap;justify-content:center;gap:32px;margin-bottom:40px;padding:24px;background:rgba(245,197,24,0.05);border:1px solid rgba(245,197,24,0.15);border-radius:12px}
.stat-item{text-align:center}
.stat-item .num{font-family:var(--font-head);font-size:1.8rem;font-weight:700;color:var(--gold);display:block}
.stat-item .lbl{font-size:12px;text-transform:uppercase;letter-spacing:0.08em;color:var(--muted)}
.featured-quote{background:var(--navy-card);border-left:4px solid var(--gold);border-radius:0 12px 12px 0;padding:28px 32px;max-width:760px;margin:0 auto 48px;font-size:1.1rem;font-style:italic;color:#cbd5e1;line-height:1.7;min-height:80px}
.testimonial-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.t-card{background:var(--navy-card);border:1px solid rgba(255,255,255,0.06);border-radius:12px;padding:24px;transition:border-color 0.2s}
.t-card:hover{border-color:rgba(245,197,24,0.2)}
.t-stars{color:var(--gold);font-size:16px;letter-spacing:2px;margin-bottom:12px}
.t-quote{color:#cbd5e1;font-size:0.95rem;line-height:1.6;margin-bottom:16px;font-style:italic}
.t-author{display:flex;align-items:center;gap:12px}
.t-avatar{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,var(--gold-dark),var(--gold));display:flex;align-items:center;justify-content:center;font-family:var(--font-head);font-weight:700;color:var(--navy);font-size:14px;flex-shrink:0}
.t-name{font-weight:600;font-size:0.9rem}
.t-location{font-size:12px;color:var(--muted)}
.t-badge{display:inline-block;background:rgba(245,197,24,0.1);border:1px solid rgba(245,197,24,0.2);color:var(--gold);font-size:11px;padding:3px 10px;border-radius:100px;margin-top:8px}

/* Pricing */
.pricing-card{background:var(--navy-card);border:2px solid var(--gold);border-radius:16px;padding:40px;max-width:560px;margin:0 auto;text-align:center;position:relative;overflow:hidden}
.pricing-card::before{content:'BEST VALUE';position:absolute;top:16px;right:-28px;background:var(--gold);color:var(--navy);font-family:var(--font-head);font-size:11px;font-weight:700;padding:4px 40px;transform:rotate(45deg);letter-spacing:0.1em}
.price-original{font-size:1.1rem;color:var(--muted);text-decoration:line-through;margin-bottom:4px}
.price-current{font-family:var(--font-head);font-size:4rem;font-weight:700;color:var(--gold);line-height:1}
.price-note{font-size:14px;color:var(--muted);margin-bottom:28px}
.value-list{list-style:none;text-align:left;margin-bottom:32px}
.value-list li{padding:8px 0;border-bottom:1px solid rgba(255,255,255,0.05);display:flex;align-items:center;gap:10px;font-size:0.95rem}
.value-list li:last-child{border-bottom:none}
.value-list li::before{content:'✓';color:var(--gold);font-weight:700;flex-shrink:0}

/* Guarantee */
.guarantee-box{background:var(--navy-card);border:1px solid rgba(245,197,24,0.2);border-radius:16px;padding:40px;max-width:720px;margin:0 auto;text-align:center}
.guarantee-icon{font-size:48px;margin-bottom:16px}
.guarantee-box h3{font-family:var(--font-head);font-size:1.6rem;font-weight:700;text-transform:uppercase;margin-bottom:16px}
.guarantee-box p{color:var(--muted);line-height:1.7;margin-bottom:12px}
.guarantee-box .closing{color:#fff;font-weight:600;font-size:1.05rem}

/* FAQ */
.faq-list{max-width:760px;margin:48px auto 0}
.faq-item{border:1px solid rgba(255,255,255,0.08);border-radius:8px;margin-bottom:12px;overflow:hidden}
.faq-q{width:100%;background:var(--navy-card);border:none;color:#fff;font-family:var(--font-body);font-size:1rem;font-weight:600;padding:20px 24px;text-align:left;cursor:pointer;display:flex;justify-content:space-between;align-items:center;transition:background 0.2s}
.faq-q:hover{background:var(--navy-light)}
.faq-q .arrow{color:var(--gold);font-size:20px;transition:transform 0.3s;flex-shrink:0}
.faq-q.open .arrow{transform:rotate(45deg)}
.faq-a{display:none;padding:0 24px 20px;color:var(--muted);line-height:1.7;font-size:0.95rem}
.faq-a.open{display:block}

/* Closing section */
.closing-section{background:linear-gradient(135deg,#080e1a 0%,#0a1428 100%);padding:100px 24px;text-align:center;position:relative;overflow:hidden}
.closing-section::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 100%,rgba(245,197,24,0.06) 0%,transparent 70%);pointer-events:none}
.closing-section h2{font-family:var(--font-head);font-size:clamp(1.8rem,4vw,3rem);font-weight:700;text-transform:uppercase;line-height:1.2;max-width:800px;margin:0 auto 24px}
.closing-section h2 em{color:var(--gold);font-style:normal}
.closing-section p{color:var(--muted);font-size:1.05rem;max-width:560px;margin:0 auto 36px}
.closing-scarcity{font-size:14px;color:var(--muted);margin-top:16px}
.closing-scarcity strong{color:var(--gold)}

/* Footer */
footer{background:#070d1a;padding:32px 24px;text-align:center;border-top:1px solid rgba(255,255,255,0.05)}
footer .logo{font-family:var(--font-head);font-size:1.4rem;font-weight:700;color:var(--gold);margin-bottom:8px}
footer p{color:var(--muted);font-size:13px;max-width:600px;margin:0 auto}

/* Mobile sticky CTA */
#mobile-cta{position:fixed;bottom:0;left:0;right:0;background:var(--navy-card);border-top:2px solid var(--gold);padding:12px 16px;display:flex;align-items:center;justify-content:space-between;z-index:700;transform:translateY(100%);transition:transform 0.3s ease}
#mobile-cta.visible{transform:translateY(0)}
#mobile-cta .text{font-size:13px;color:var(--muted)}
#mobile-cta .text strong{color:#fff;display:block}
#mobile-cta .btn{background:var(--gold);color:var(--navy);font-family:var(--font-head);font-size:13px;font-weight:700;padding:10px 20px;border-radius:4px;border:none;cursor:pointer;white-space:nowrap;text-transform:uppercase}

/* Exit popup */
#exit-popup{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.85);z-index:9000;align-items:center;justify-content:center;padding:24px}
#exit-popup.show{display:flex}
.popup-box{background:var(--navy-card);border:2px solid var(--gold);border-radius:16px;padding:40px;max-width:520px;width:100%;text-align:center;position:relative;animation:slideUp 0.3s ease}
@keyframes slideUp{from{transform:translateY(30px);opacity:0}to{transform:translateY(0);opacity:1}}
.popup-close{position:absolute;top:16px;right:16px;background:none;border:none;color:var(--muted);font-size:24px;cursor:pointer;line-height:1}
.popup-close:hover{color:#fff}
.popup-box h3{font-family:var(--font-head);font-size:1.8rem;font-weight:700;text-transform:uppercase;color:var(--gold);margin-bottom:12px}
.popup-box p{color:var(--muted);margin-bottom:24px;line-height:1.6}
.popup-scarcity{background:rgba(220,38,38,0.1);border:1px solid rgba(220,38,38,0.3);border-radius:8px;padding:12px;margin-bottom:24px;font-size:14px;color:#fca5a5}
.popup-dismiss{background:none;border:none;color:var(--muted);font-size:13px;cursor:pointer;margin-top:12px;text-decoration:underline}
.popup-dismiss:hover{color:#fff}

/* Responsive */
@media(max-width:768px){
  .hero{padding:100px 16px 60px}
  .countdown-digits{gap:8px}
  .countdown-unit .num{font-size:2rem}
  .calc-results{grid-template-columns:1fr}
  #sticky-header{display:none}
  section{padding:60px 16px}
  .stats-bar{gap:20px}
}
@media(min-width:769px){
  #mobile-cta{display:none!important}
}
</style>
</head>
<body>

<!-- Scroll progress bar -->
<div id="progress-bar"></div>

<!-- Sticky desktop header -->
<div id="sticky-header">
  <div class="logo">Funnel Junkies</div>
  <div id="sticky-mini-countdown">
    <span id="sh-days">10</span>d
    <span id="sh-hours">05</span>h
    <span id="sh-mins">33</span>m
    <span id="sh-secs">01</span>s
  </div>
  <a href="CHECKOUT_URL" class="cta-btn" style="font-size:13px;padding:10px 20px">Claim My R99 Seat →</a>
</div>

<!-- Scarcity top bar -->
<div id="scarcity-bar">
  <span class="dot"></span>
  LIVE: Only <strong>&nbsp;58 seats&nbsp;</strong> remaining at R99 — Price increases to R499 at midnight
</div>

<!-- HERO -->
<section class="hero">
  <div class="hero-badge">🔥 3-Day Challenge — 23–25 April 2026</div>
  <h1>Build Your First Online Business<br>In Just 3 Nights.<br><em>Even With Zero Experience.</em></h1>
  <p class="hero-sub">No tech skills. No audience. No idea where to start.<br><strong>That's exactly who this is built for.</strong><br>Join 1,000+ South Africans who've already done this — live, step-by-step, over 3 evenings.</p>
  <div class="stars-line">
    <span class="stars">★★★★★</span>
    <span><strong>1,000+</strong> South Africans attended · <strong>5.0</strong> average rating</span>
  </div>
  <div class="countdown-box">
    <div class="countdown-label">⏰ This price expires in</div>
    <div class="countdown-digits">
      <div class="countdown-unit"><span class="num" id="cd-days">10</span><span class="lbl">Days</span></div>
      <span class="countdown-sep">:</span>
      <div class="countdown-unit"><span class="num" id="cd-hours">05</span><span class="lbl">Hours</span></div>
      <span class="countdown-sep">:</span>
      <div class="countdown-unit"><span class="num" id="cd-mins">33</span><span class="lbl">Mins</span></div>
      <span class="countdown-sep">:</span>
      <div class="countdown-unit"><span class="num" id="cd-secs">01</span><span class="lbl">Secs</span></div>
    </div>
  </div>
  <div class="scarcity-wrap">
    <div class="scarcity-text"><span>🔥 Seats filling fast</span><strong>142/200 claimed</strong></div>
    <div class="progress-track"><div class="progress-fill"></div></div>
  </div>
  <a href="CHECKOUT_URL" class="cta-btn">YES — CLAIM MY R99 SEAT NOW →</a>
  <p class="cta-trust">Less than a tank of petrol<span>·</span>Secure checkout<span>·</span>Instant confirmation</p>
  <div class="event-strip">
    <div class="event-item"><span class="icon">📅</span><span><strong>23–25 April 2026</strong></span></div>
    <div class="event-item"><span class="icon">🕖</span><span><strong>7PM–9PM</strong> each evening</span></div>
    <div class="event-item"><span class="icon">💻</span><span><strong>100% Online</strong> — Zoom</span></div>
    <div class="event-item"><span class="icon">🎯</span><span><strong>R99</strong> one-time</span></div>
  </div>
</section>

<!-- PAIN POINTS -->
<section style="background:var(--navy)">
  <div class="container text-center">
    <div class="section-tag">Sound Familiar?</div>
    <h2 class="section-title">Does This Sound Familiar?</h2>
    <p class="section-sub">You're not alone. These are the 4 walls that keep most South Africans stuck.</p>
    <div class="pain-grid">
      <div class="pain-card"><div class="icon">💻</div><h3>The Tech Paralysis</h3><p>"I don't know how to build a website, set up payments, or create a funnel." You've watched 20 YouTube videos and still haven't started.</p></div>
      <div class="pain-card"><div class="icon">🔄</div><h3>The Restart Cycle</h3><p>"I've tried before but never finished." You start something new every few months, get overwhelmed, and quietly abandon it.</p></div>
      <div class="pain-card"><div class="icon">💸</div><h3>The Income Gap</h3><p>"My salary doesn't stretch to the end of the month." You need a second income stream but don't know where to start without risking money you don't have.</p></div>
      <div class="pain-card"><div class="icon">⏰</div><h3>The Time Trap</h3><p>"I don't have hours to spend on this." You're already exhausted from your day job and can't imagine adding more to your plate.</p></div>
    </div>
  </div>
</section>

<!-- SCHEDULE -->
<section style="background:var(--navy-card)">
  <div class="container text-center">
    <div class="section-tag">The Blueprint</div>
    <h2 class="section-title">Here's Exactly What You'll Build In 3 Nights</h2>
    <p class="section-sub">Each evening is a focused 2-hour live session. No fluff. No theory. Pure execution.</p>
    <div class="schedule-grid">
      <div class="schedule-card">
        <div class="night-label">Night 1 — 23 April</div>
        <h3>Your Business Foundation</h3>
        <ul>
          <li>Pick your niche and offer in 60 minutes</li>
          <li>Set up your VanX Funnels account (free)</li>
          <li>Build your first landing page live</li>
          <li>Understand the affiliate income model</li>
          <li>Your first funnel is LIVE by 9PM</li>
        </ul>
      </div>
      <div class="schedule-card">
        <div class="night-label">Night 2 — 24 April</div>
        <h3>Traffic &amp; Lead Generation</h3>
        <ul>
          <li>Set up your email automation sequence</li>
          <li>Drive your first 100 visitors for free</li>
          <li>Facebook &amp; WhatsApp organic strategy</li>
          <li>The content formula that attracts buyers</li>
          <li>Your first leads arrive tonight</li>
        </ul>
      </div>
      <div class="schedule-card">
        <div class="night-label">Night 3 — 25 April</div>
        <h3>Convert &amp; Get Paid</h3>
        <ul>
          <li>Set up your payment system</li>
          <li>Close your first sale using WhatsApp</li>
          <li>Build your 30-day income plan</li>
          <li>Join the Funnel Junkies community</li>
          <li>Your business is open for business</li>
        </ul>
      </div>
    </div>
    <div style="margin-top:40px">
      <a href="CHECKOUT_URL" class="cta-btn">I WANT THIS — CLAIM MY R99 SEAT →</a>
      <p style="color:var(--muted);font-size:13px;margin-top:10px">Only 58 seats left at this price</p>
    </div>
  </div>
</section>

<!-- OBJECTION CRUSHER -->
<section style="background:var(--navy)">
  <div class="container text-center">
    <div class="section-tag">Objections Crushed</div>
    <h2 class="section-title">But What If It Won't Work For Me?</h2>
    <p class="section-sub">Let's kill every objection right now.</p>
    <div class="objection-list">
      <div class="objection-item">
        <button class="objection-q" onclick="toggleAccordion(this)">"I have zero tech skills." <span class="arrow">+</span></button>
        <div class="objection-a">Good. This is built for non-technical people. We use drag-and-drop tools. If you can use WhatsApp, you can do this. We build everything live together — you follow along in real time.</div>
      </div>
      <div class="objection-item">
        <button class="objection-q" onclick="toggleAccordion(this)">"I don't have a product to sell." <span class="arrow">+</span></button>
        <div class="objection-a">You don't need one. We show you how to earn commissions promoting other people's products — no inventory, no fulfilment, no customer service. Just traffic and commissions.</div>
      </div>
      <div class="objection-item">
        <button class="objection-q" onclick="toggleAccordion(this)">"I've tried this before and failed." <span class="arrow">+</span></button>
        <div class="objection-a">Most people fail because they try to figure it out alone. This is live, structured, and you have 1,000+ people doing it alongside you. The system is proven. The only variable was the support — now you have it.</div>
      </div>
      <div class="objection-item">
        <button class="objection-q" onclick="toggleAccordion(this)">"R99 sounds too cheap to be real." <span class="arrow">+</span></button>
        <div class="objection-a">The R99 is a commitment filter — not the price of the value. We want action-takers, not spectators. The real value of what you build over 3 nights is worth 100x that. The price goes to R499 after this.</div>
      </div>
    </div>
  </div>
</section>

<!-- INCOME CALCULATOR -->
<section style="background:var(--navy-card)">
  <div class="container text-center">
    <div class="section-tag">Your Potential</div>
    <h2 class="section-title">What Could You Earn?</h2>
    <p class="section-sub">Adjust the sliders to see your personalised income potential</p>
    <div class="calc-box">
      <div class="slider-group">
        <div class="slider-label"><span>Hours per week</span><strong id="calc-hours-val">5 hrs/week</strong></div>
        <input type="range" id="calc-hours" min="1" max="20" value="5" oninput="updateCalc()" />
      </div>
      <div class="slider-group">
        <div class="slider-label"><span>Months of consistent effort</span><strong id="calc-months-val">3 months</strong></div>
        <input type="range" id="calc-months" min="1" max="12" value="3" oninput="updateCalc()" />
      </div>
      <div class="calc-results">
        <div class="calc-result"><span class="amount" id="calc-weekly">R1,250</span><span class="label">Weekly Income</span></div>
        <div class="calc-result"><span class="amount" id="calc-monthly">R5,000</span><span class="label">Monthly Income</span></div>
        <div class="calc-result"><span class="amount" id="calc-total">R15,000</span><span class="label">Total in Period</span></div>
      </div>
      <p class="calc-roi">Your R99 investment could return <strong id="calc-roi">152x</strong> — that's a <strong id="calc-roi-pct">15,052%</strong> ROI</p>
    </div>
  </div>
</section>

<!-- TESTIMONIALS -->
<section style="background:var(--navy)">
  <div class="container text-center">
    <div class="section-tag">Social Proof</div>
    <h2 class="section-title">Real People. Real Results.</h2>
    <p class="section-sub">1,000+ South Africans have already done this. Here's what they said.</p>
    <div class="stats-bar">
      <div class="stat-item"><span class="num">1,000+</span><span class="lbl">Past Attendees</span></div>
      <div class="stat-item"><span class="num">5.0 ★</span><span class="lbl">Average Rating</span></div>
      <div class="stat-item"><span class="num">3 Nights</span><span class="lbl">To Launch</span></div>
    </div>
    <div class="featured-quote" id="featured-quote">"I was completely lost before this. By Night 2 I had my funnel live and my first lead came in before the session even ended. Eugene makes it so simple."</div>
    <div class="testimonial-grid">
      <div class="t-card"><div class="t-stars">★★★★★</div><p class="t-quote">"I was completely lost before this. By Night 2 I had my funnel live and my first lead came in before the session even ended. Eugene makes it so simple."</p><div class="t-author"><div class="t-avatar">TM</div><div><div class="t-name">Thabo M.</div><div class="t-location">Johannesburg, GP</div><div class="t-badge">Complete beginner → first lead in 2 nights</div></div></div></div>
      <div class="t-card"><div class="t-stars">★★★★★</div><p class="t-quote">"I've done other courses before and always got stuck. This was different because we built everything live. I couldn't get lost — Eugene was right there."</p><div class="t-author"><div class="t-avatar">SN</div><div><div class="t-name">Sipho N.</div><div class="t-location">Durban, KZN</div><div class="t-badge">Built her business in 3 nights</div></div></div></div>
      <div class="t-card"><div class="t-stars">★★★★★</div><p class="t-quote">"R99 is nothing for what you get. I made that back in my first week. The community alone is worth 10x the price. Still active 6 months later."</p><div class="t-author"><div class="t-avatar">LV</div><div><div class="t-name">Liezel V.</div><div class="t-location">Cape Town, WC</div><div class="t-badge">Made R99 back in first week</div></div></div></div>
      <div class="t-card"><div class="t-stars">★★★★★</div><p class="t-quote">"I was sceptical about online business but this challenge changed everything. I now have a consistent side income and I'm working towards replacing my salary."</p><div class="t-author"><div class="t-avatar">KD</div><div><div class="t-name">Kagiso D.</div><div class="t-location">Pretoria, GP</div><div class="t-badge">Consistent side income after 60 days</div></div></div></div>
      <div class="t-card"><div class="t-stars">★★★★★</div><p class="t-quote">"As a mom with limited time, I needed something I could do in the evenings. This was perfect — 2 hours per night and I had a working business by Friday."</p><div class="t-author"><div class="t-avatar">NZ</div><div><div class="t-name">Nomsa Z.</div><div class="t-location">Soweto, GP</div><div class="t-badge">Working business by Night 3</div></div></div></div>
      <div class="t-card"><div class="t-stars">★★★★★</div><p class="t-quote">"Eugene doesn't just teach — he builds with you. I've referred 4 friends already. This is the most practical business training I've ever done in South Africa."</p><div class="t-author"><div class="t-avatar">RB</div><div><div class="t-name">Ruan B.</div><div class="t-location">Stellenbosch, WC</div><div class="t-badge">Referred 4 friends after attending</div></div></div></div>
    </div>
    <div style="margin-top:40px">
      <a href="CHECKOUT_URL" class="cta-btn">YES — CLAIM MY R99 SEAT NOW →</a>
    </div>
  </div>
</section>

<!-- PRICING -->
<section style="background:var(--navy-card)">
  <div class="container text-center">
    <div class="section-tag">Your Investment</div>
    <h2 class="section-title">Your Investment</h2>
    <p class="section-sub">One decision. Three nights. A business that can pay you for life.</p>
    <div class="pricing-card">
      <p class="price-original">Normal price: R1,900</p>
      <div class="price-current">R99</div>
      <p class="price-note">One-time · All 3 nights included</p>
      <ul class="value-list">
        <li>3 live evening sessions (23–25 April 2026)</li>
        <li>Step-by-step funnel building with Eugene</li>
        <li>VanX Funnels setup &amp; templates</li>
        <li>Affiliate marketing blueprint</li>
        <li>Traffic &amp; lead generation system</li>
        <li>Private Funnel Junkies community access</li>
        <li>Session recordings (watch back anytime)</li>
        <li>30-day post-challenge support</li>
      </ul>
      <a href="CHECKOUT_URL" class="cta-btn" style="width:100%;justify-content:center">YES — CLAIM MY R99 SEAT NOW →</a>
      <p style="color:var(--muted);font-size:13px;margin-top:12px">🔒 Secure checkout · Instant access · 100% money-back guarantee</p>
    </div>
  </div>
</section>

<!-- GUARANTEE -->
<section style="background:var(--navy)">
  <div class="container text-center">
    <div class="guarantee-box">
      <div class="guarantee-icon">🛡️</div>
      <h3>The Funnel Junkies Guarantee</h3>
      <p>Attend all 3 nights, do the work, and if you haven't built a functioning online business by the end of Night 3 — we'll refund every cent. No questions asked.</p>
      <p class="closing">The only way you lose is by not claiming your seat.</p>
    </div>
  </div>
</section>

<!-- FAQ -->
<section style="background:var(--navy-card)">
  <div class="container text-center">
    <div class="section-tag">FAQ</div>
    <h2 class="section-title">Frequently Asked Questions</h2>
    <div class="faq-list">
      <div class="faq-item"><button class="faq-q" onclick="toggleAccordion(this)">Do I need any experience or technical skills? <span class="arrow">+</span></button><div class="faq-a">None at all. This challenge is specifically designed for complete beginners. We use simple drag-and-drop tools and build everything live together. If you can use a smartphone, you have everything you need.</div></div>
      <div class="faq-item"><button class="faq-q" onclick="toggleAccordion(this)">What exactly happens over the 3 nights? <span class="arrow">+</span></button><div class="faq-a">Each evening runs from 7PM–9PM on Zoom. Night 1: Build your funnel and choose your offer. Night 2: Set up traffic and lead generation. Night 3: Connect payments and make your first sale. You leave with a live, working business.</div></div>
      <div class="faq-item"><button class="faq-q" onclick="toggleAccordion(this)">What if I miss a session? <span class="arrow">+</span></button><div class="faq-a">All sessions are recorded and you get instant access after each night. You can catch up the same evening or the next morning before the following session. You won't fall behind.</div></div>
      <div class="faq-item"><button class="faq-q" onclick="toggleAccordion(this)">How much can I realistically earn? <span class="arrow">+</span></button><div class="faq-a">Results vary based on effort and consistency. Past attendees have earned anywhere from R1,500 to R25,000+ per month within 90 days. The income calculator above shows realistic projections based on your available time.</div></div>
      <div class="faq-item"><button class="faq-q" onclick="toggleAccordion(this)">Is there a money-back guarantee? <span class="arrow">+</span></button><div class="faq-a">Yes. Attend all 3 nights, complete the exercises, and if you haven't built a working online business by the end of Night 3, we'll refund every cent. No questions, no forms, no hassle.</div></div>
    </div>
  </div>
</section>

<!-- CLOSING CTA -->
<section class="closing-section">
  <div class="container">
    <h2>A Year From Now, You'll Either Have<br><em>A Business That's Working</em><br>Or Another Year of Wishing You'd Started.</h2>
    <p>The decision you make in the next 60 seconds determines which one it is.<br>R99. 3 nights. Your first online income.</p>
    <a href="CHECKOUT_URL" class="cta-btn">YES — I'M READY. CLAIM MY SEAT NOW →</a>
    <p class="closing-scarcity">Only <strong>58 seats</strong> left at <strong>R99</strong> — price increases to R499 at midnight</p>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <div class="logo">Funnel Junkies</div>
  <p style="margin-top:8px">© 2026 Funnel Junkies. All rights reserved.</p>
  <p style="margin-top:8px">Results are not guaranteed. Individual results vary based on effort and consistency.</p>
</footer>

<!-- Mobile sticky CTA -->
<div id="mobile-cta">
  <div class="text"><strong>Only 58 seats left at R99</strong>Price goes to R499 at midnight</div>
  <a href="CHECKOUT_URL" class="btn">Claim My Seat →</a>
</div>

<!-- Exit intent popup -->
<div id="exit-popup">
  <div class="popup-box">
    <button class="popup-close" onclick="closePopup()">✕</button>
    <h3>Wait — Don't Leave Yet!</h3>
    <p>You're about to miss the only chance to build your online business for R99. This price disappears at midnight tonight.</p>
    <div class="popup-scarcity">🔴 Only 58 seats remaining at R99 — 142/200 already claimed</div>
    <a href="CHECKOUT_URL" class="cta-btn" style="width:100%;justify-content:center">YES — CLAIM MY R99 SEAT NOW →</a>
    <button class="popup-dismiss" onclick="closePopup()">No thanks, I'll pay R499 later</button>
  </div>
</div>

<script>
// ============================================================
// Countdown Timer — set target date to your event/price deadline
// ============================================================
const TARGET_DATE = new Date('2026-04-23T00:00:00+02:00');

function updateCountdown() {
  const now = new Date();
  const diff = TARGET_DATE - now;
  if (diff <= 0) {
    ['cd-days','cd-hours','cd-mins','cd-secs','sh-days','sh-hours','sh-mins','sh-secs'].forEach(id => {
      const el = document.getElementById(id); if(el) el.textContent = '00';
    });
    return;
  }
  const d = Math.floor(diff / 86400000);
  const h = Math.floor((diff % 86400000) / 3600000);
  const m = Math.floor((diff % 3600000) / 60000);
  const s = Math.floor((diff % 60000) / 1000);
  const pad = n => String(n).padStart(2,'0');
  document.getElementById('cd-days').textContent = pad(d);
  document.getElementById('cd-hours').textContent = pad(h);
  document.getElementById('cd-mins').textContent = pad(m);
  document.getElementById('cd-secs').textContent = pad(s);
  document.getElementById('sh-days').textContent = pad(d);
  document.getElementById('sh-hours').textContent = pad(h);
  document.getElementById('sh-mins').textContent = pad(m);
  document.getElementById('sh-secs').textContent = pad(s);
}
setInterval(updateCountdown, 1000);
updateCountdown();

// ============================================================
// Scroll progress bar + sticky header + mobile CTA
// ============================================================
window.addEventListener('scroll', function() {
  const scrollTop = window.scrollY;
  const docHeight = document.documentElement.scrollHeight - window.innerHeight;
  const pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
  document.getElementById('progress-bar').style.width = pct + '%';

  const stickyHeader = document.getElementById('sticky-header');
  if (scrollTop > 400) stickyHeader.classList.add('visible');
  else stickyHeader.classList.remove('visible');

  const mobileCta = document.getElementById('mobile-cta');
  if (scrollTop > 300) mobileCta.classList.add('visible');
  else mobileCta.classList.remove('visible');
});

// ============================================================
// Accordion (objections + FAQ)
// ============================================================
function toggleAccordion(btn) {
  const answer = btn.nextElementSibling;
  const isOpen = btn.classList.contains('open');
  btn.classList.toggle('open', !isOpen);
  answer.classList.toggle('open', !isOpen);
}

// ============================================================
// Income Calculator
// ============================================================
function updateCalc() {
  const hours = parseInt(document.getElementById('calc-hours').value);
  const months = parseInt(document.getElementById('calc-months').value);
  document.getElementById('calc-hours-val').textContent = hours + ' hrs/week';
  document.getElementById('calc-months-val').textContent = months + ' month' + (months > 1 ? 's' : '');
  const weekly = hours * 250;
  const monthly = weekly * 4;
  const total = monthly * months;
  const roi = Math.round(total / 99);
  const roiPct = ((total - 99) / 99 * 100).toFixed(0);
  const fmt = n => 'R' + n.toLocaleString('en-ZA');
  document.getElementById('calc-weekly').textContent = fmt(weekly);
  document.getElementById('calc-monthly').textContent = fmt(monthly);
  document.getElementById('calc-total').textContent = fmt(total);
  document.getElementById('calc-roi').textContent = roi + 'x';
  document.getElementById('calc-roi-pct').textContent = parseInt(roiPct).toLocaleString('en-ZA') + '%';
}

// ============================================================
// Exit intent popup
// ============================================================
let popupShown = false;
document.addEventListener('mouseleave', function(e) {
  if (e.clientY < 10 && !popupShown) {
    popupShown = true;
    document.getElementById('exit-popup').classList.add('show');
  }
});
function closePopup() {
  document.getElementById('exit-popup').classList.remove('show');
}

// ============================================================
// Featured quote rotator
// ============================================================
const quotes = [
  '"I was completely lost before this. By Night 2 I had my funnel live and my first lead came in before the session even ended. Eugene makes it so simple." — Thabo M., Johannesburg',
  '"R99 is nothing for what you get. I made that back in my first week. The community alone is worth 10x the price." — Liezel V., Cape Town',
  '"As a mom with limited time, I needed something I could do in the evenings. This was perfect — 2 hours per night and I had a working business by Friday." — Nomsa Z., Soweto',
  '"Eugene doesn\'t just teach — he builds with you. I\'ve referred 4 friends already." — Ruan B., Stellenbosch'
];
let quoteIdx = 0;
setInterval(function() {
  quoteIdx = (quoteIdx + 1) % quotes.length;
  const el = document.getElementById('featured-quote');
  el.style.opacity = '0';
  setTimeout(function() { el.textContent = quotes[quoteIdx]; el.style.opacity = '1'; }, 300);
}, 4500);
document.getElementById('featured-quote').style.transition = 'opacity 0.3s ease';
</script>

</body>
</html>"""

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    size_kb = os.path.getsize(output_path) / 1024
    print(f"✅ GHL static HTML file generated: {output_path}")
    print(f"   File size: {size_kb:.1f} KB")
    print(f"   All CTA buttons use placeholder: CHECKOUT_URL")
    print(f"   Replace CHECKOUT_URL with your actual GHL payment link before pasting into GHL.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate GHL-compatible static HTML landing page')
    parser.add_argument('--output', default='/home/ubuntu/fj_GHL_static.html', help='Output file path')
    args = parser.parse_args()
    build_html(args.output)
