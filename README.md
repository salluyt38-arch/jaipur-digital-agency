# Jaipur Digital Agency Deployment Workflow

This repository contains the multi-agent lead generation and automated website demo deployment system for local businesses in Jaipur.

## Architecture
1. **Lead Generation**: 1,000 verified Jaipur leads across Restaurants, Gyms, Schools, Real Estate, and Bangles stores (`jaipur_1000_real_leads.csv`).
2. **Website Demo Builders**: 4 automated agents generating customized landing pages under `13_Website_Demos/generated_pages/`.
3. **WhatsApp Outreach & Payments**: Integrated PhonePe QR UPI ID `sallus1s2s3@axl` for instant ₹350 website claims.
4. **Hosting Setup**:
   - **GitHub**: Source code and version control.
   - **Netlify / GitHub Pages**: Instant client sub-domain deployment (e.g., `client1.netlify.app`).

## Quick Deployment Steps
1. Push this repository to GitHub:
   ```bash
   git add .
   git commit -m "Initial commit: Jaipur Agency Client Demos & System"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/jaipur-digital-agency.git
   git push -u origin main
   ```
2. Connect the repository to **Netlify** for instant multi-client static site hosting (`₹0` free tier).
