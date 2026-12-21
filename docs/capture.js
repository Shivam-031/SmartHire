const { chromium } = require('C:/Users/shiva/AppData/Roaming/npm/node_modules/playwright');
const path = require('path');
const fs = require('fs');

const OUT_DIR = path.resolve(__dirname, 'screenshots');
if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

const TOKEN = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwiZW1haWwiOiJkZW1vQHNtYXJ0aGlyZS5jb20iLCJleHAiOjE3OTMzODc3MjcsImlhdCI6MTc5Mjc4MjkyN30.PYCv-GfZSV0gOC4YFLHqG0WKfcTSoqPrQ7Py_GN25ZI';
const USER = {
  id: 1,
  name: 'Alex Chen',
  email: 'demo@smarthire.com',
  target_field: 'it',
  target_role: 'Frontend Developer'
};

async function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

(async () => {
  console.log('[Capture] Launching Playwright Chrome...');
  const browser = await chromium.launch({
    channel: 'chrome',
    headless: true,
  });

  const context = await browser.newContext({
    viewport: { width: 1440, height: 900 },
    deviceScaleFactor: 1.5,
  });

  const page = await context.newPage();

  // 1. Landing Page - Hero
  console.log('[Capture] 01_home_hero.png');
  await page.goto('http://localhost:5173/#/', { waitUntil: 'load', timeout: 15000 });
  await sleep(1500);
  await page.screenshot({ path: path.join(OUT_DIR, '01_home_hero.png') });

  // 2. Landing Page - Tracks Section
  console.log('[Capture] 02_home_tracks.png');
  await page.evaluate(() => {
    const el = document.getElementById('tracks');
    if (el) el.scrollIntoView({ behavior: 'instant', block: 'start' });
  });
  await sleep(1000);
  await page.screenshot({ path: path.join(OUT_DIR, '02_home_tracks.png') });

  // 3. Login Page
  console.log('[Capture] 03_auth_login.png');
  await page.evaluate(() => { window.location.hash = '#/login'; });
  await sleep(1200);
  await page.screenshot({ path: path.join(OUT_DIR, '03_auth_login.png') });

  // 4. Inject Auth State
  console.log('[Capture] Injecting auth state...');
  await page.evaluate(({ token, user }) => {
    localStorage.setItem('smarthire_token', token);
    localStorage.setItem('token', token);
    localStorage.setItem('smarthire_user', JSON.stringify(user));
  }, { token: TOKEN, user: USER });

  // 5. Field Selection Page
  console.log('[Capture] 04_field_select.png');
  await page.evaluate(() => { window.location.hash = '#/fields'; });
  await sleep(2000);
  await page.screenshot({ path: path.join(OUT_DIR, '04_field_select.png') });

  // 6. Role Selection Page
  console.log('[Capture] 05_role_select.png');
  await page.evaluate(() => { window.location.hash = '#/roles'; });
  await sleep(2000);
  await page.screenshot({ path: path.join(OUT_DIR, '05_role_select.png') });

  // 7. Resume Upload Page
  console.log('[Capture] 06_resume_upload.png');
  await page.evaluate(() => { window.location.hash = '#/resume'; });
  await sleep(2000);
  await page.screenshot({ path: path.join(OUT_DIR, '06_resume_upload.png') });

  // 8. Resume Editor Page
  console.log('[Capture] 07_resume_editor.png');
  await page.evaluate(() => { window.location.hash = '#/editor'; });
  await sleep(2500);
  await page.screenshot({ path: path.join(OUT_DIR, '07_resume_editor.png') });

  // 9. ATS Audit Page
  console.log('[Capture] 08_ats_report.png');
  await page.evaluate(() => { window.location.hash = '#/ats'; });
  await sleep(2000);
  await page.screenshot({ path: path.join(OUT_DIR, '08_ats_report.png') });

  // 10. Interview Preparation Page
  console.log('[Capture] 09_interview_stage.png');
  await page.evaluate(() => { window.location.hash = '#/interview'; });
  await sleep(2000);
  await page.screenshot({ path: path.join(OUT_DIR, '09_interview_stage.png') });

  await browser.close();
  console.log('[Capture] Complete! All screenshots saved in:', OUT_DIR);
})();

