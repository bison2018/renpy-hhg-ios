// app.js - 最简完整版（首页 + 留言 + 隐私政策 + 服务条款 + 英文帮助页面）
const http = require('http');
const fs = require('fs');
const path = require('path');

// 创建 log 文件夹
const logDir = path.join(__dirname, 'log');
if (!fs.existsSync(logDir)) {
  fs.mkdirSync(logDir);
}

const messageFile = path.join(logDir, 'messages.txt');

// ====================== 首页 HTML ======================
const homeHtml = `
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>renpy HHG</title>
  <style>
    body {
      margin: 0;
      min-height: 100vh;
      background: #0d001a;
      color: #ffffff;
      font-family: system-ui, -apple-system, sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 20px;
      box-sizing: border-box;
    }
    .container {
      max-width: 800px;
      width: 100%;
      text-align: center;
    }
    h1 {
      font-size: 5rem;
      margin: 0.2em 0;
      background: linear-gradient(90deg, #ff6b6b, #ffe66d, #a3e635);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .usage {
      font-size: 1.8rem;
      color: #80e1ff;
      letter-spacing: 2px;
      margin-top: 1em;
      line-height: 1.5;
    }
    .download-btn {
      display: inline-block;
      margin-top: 1.5rem;
      padding: 14px 40px;
      background: linear-gradient(90deg, #4da6ff, #80e1ff);
      color: white;
      text-decoration: none;
      border-radius: 8px;
      font-size: 1.4rem;
      font-weight: bold;
      transition: all 0.2s;
    }
    .download-btn:hover {
      transform: scale(1.05);
      opacity: 0.9;
    }
    .info {
      margin: 3rem 0 2rem;
      font-size: 1.2rem;
      color: #cccccc;
    }
    a {
      color: #4da6ff;
      text-decoration: none;
      margin: 0 1em;
    }
    a:hover { text-decoration: underline; }
    /* 浮动按钮 */
    .fab {
      position: fixed;
      bottom: 30px;
      right: 30px;
      width: 60px;
      height: 60px;
      background: linear-gradient(135deg, #ff6b6b, #a3e635);
      border-radius: 50%;
      box-shadow: 0 4px 15px rgba(0,0,0,0.5);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      z-index: 1000;
      transition: transform 0.2s;
    }
    .fab:hover { transform: scale(1.1); }
    .fab span {
      font-size: 2.2rem;
      font-weight: bold;
      color: white;
    }
    /* 留言弹窗 */
    .modal {
      display: none;
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(0,0,0,0.7);
      z-index: 2000;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .modal-content {
      background: rgba(20,20,40,0.95);
      padding: 2rem;
      border-radius: 12px;
      max-width: 450px;
      width: 100%;
      position: relative;
      border: 1px solid rgba(255,255,255,0.1);
    }
    .close {
      position: absolute;
      top: 10px;
      right: 15px;
      font-size: 2rem;
      color: #aaa;
      cursor: pointer;
    }
    .close:hover { color: white; }
    input, textarea {
      width: 100%;
      padding: 12px;
      margin: 10px 0;
      border: 1px solid #444;
      border-radius: 6px;
      background: #111;
      color: white;
      font-size: 1rem;
      box-sizing: border-box;
    }
    textarea { height: 120px; resize: vertical; }
    button {
      background: linear-gradient(90deg, #ff6b6b, #a3e635);
      color: white;
      border: none;
      padding: 12px;
      font-size: 1.1rem;
      border-radius: 6px;
      cursor: pointer;
      width: 100%;
      margin-top: 10px;
    }
    button:hover { opacity: 0.9; }
    .msg {
      margin-top: 1rem;
      text-align: center;
      font-weight: bold;
    }
    .success { color: #a3e635; }
    .error { color: #ff6b6b; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Welcome to renpy HHG</h1>
   
    <div class="usage">
      I'm about to take this app offline. I hope my other projects will have the chance to meet you all someday.^_^
    </div>
    
   
    <a href="https://play.google.com/store/apps/details?id=com.gamingforever.renpy" class="download-btn" target="_blank" rel="noopener noreferrer" style="background: linear-gradient(90deg, #34c759, #86efac); margin: 0.8rem;">
      Android: Google Play 
    </a>
    <a href="https://apps.apple.com/us/app/renpy-hhg/id6759212091" class="download-btn" target="_blank" rel="noopener noreferrer" style="background: linear-gradient(90deg, #007aff, #60a5fa); margin: 0.8rem;">
      iOS: App Store
    </a>
    <a href="https://patreon.com/HH_games?utm_medium=unknown&utm_source=join_link&utm_campaign=creatorshare_creator&utm_content=copyLink" class="download-btn" target="_blank" rel="noopener noreferrer" style="background: linear-gradient(90deg, #ff0015, #60a5fa); margin: 0.8rem;">
      Patreon
    </a>

    <!-- 新增帮助按钮 -->
    <a href="/help" class="download-btn" 
       style="background: linear-gradient(90deg, #9f7aea, #d6bcfa); margin: 0.8rem;">
      Help / Usage Guide
    </a>
   
    <div class="info">
      <p>This is a simple Ren‘py Runner app</p>
      <p>
        <a href="/privacy">Privacy Policy</a> •
        <a href="/terms">Terms of Service</a>
      </p>
    </div>
  </div>

  <!-- 浮动留言按钮 -->
  <div class="fab" onclick="document.getElementById('modal').style.display='flex'">+</div>

  <!-- 留言弹窗 -->
  <div id="modal" class="modal" onclick="event.target===this && (this.style.display='none')">
    <div class="modal-content">
      <span class="close" onclick="document.getElementById('modal').style.display='none'">×</span>
      <h2>Leave a Message</h2>
      <form id="form">
        <input type="email" id="email" placeholder="Your email (required)" required>
        <textarea id="message" placeholder="Your message..." required></textarea>
        <button type="submit">Submit</button>
        <div id="status" class="msg"></div>
      </form>
    </div>
  </div>

  <script>
    document.getElementById('form').onsubmit = async function(e) {
      e.preventDefault();
      const email = document.getElementById('email').value.trim();
      const message = document.getElementById('message').value.trim();
      const status = document.getElementById('status');

      if (!email || !message) {
        status.className = 'msg error';
        status.textContent = 'Please fill in both fields';
        return;
      }

      status.className = 'msg';
      status.textContent = 'Submitting...';

      try {
        const response = await fetch('/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          body: 'email=' + encodeURIComponent(email) + '&message=' + encodeURIComponent(message)
        });
       
        if (response.ok) {
          status.className = 'msg success';
          status.textContent = 'Submitted successfully!';
          document.getElementById('form').reset();
          setTimeout(() => {
            document.getElementById('modal').style.display = 'none';
          }, 1500);
        } else {
          throw new Error();
        }
      } catch (err) {
        status.className = 'msg error';
        status.textContent = 'Failed to submit. Please try again.';
      }
    };
  </script>
</body>
</html>
`;

// ====================== 隐私政策完整 HTML ======================
const privacyHtml = `
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Privacy Policy - renpy HHG</title>
  <style>
    body {
      margin: 0;
      padding: 40px 20px;
      background-color: #000000;
      color: #ffffff;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      line-height: 1.6;
      max-width: 800px;
      margin: 0 auto;
    }
    h1, h2 { color: #ffffff; }
    a { color: #4da6ff; text-decoration: none; }
    a:hover { text-decoration: underline; }
    .last-updated { font-style: italic; color: #cccccc; }
  </style>
</head>
<body>
<h1>Privacy Policy</h1>
<p class="last-updated">Last updated: February 15, 2026</p>
<p>bison ("we", "us", or "our"), as the individual developer of the renpy HHG mobile application ("App"), is committed to protecting your privacy. This Privacy Policy explains our practices regarding the collection, use, and disclosure of information when you use the App.</p>
<h2>1. Information We Collect</h2>
<p>The renpy HHG App is a simple web viewer that loads and displays content exclusively from http://gamingforever.win/. We do not collect, store, process, or transmit any personal information from users.</p>
<p>No data is collected by the App itself, including but not limited to:</p>
<ul>
  <li>Device identifiers</li>
  <li>IP addresses</li>
  <li>Location data</li>
  <li>Usage analytics</li>
  <li>Crash logs</li>
  <li>Any other personally identifiable information</li>
</ul>
<p>The hosted website at http://gamingforever.win/ also does not collect, store, or process any user data. It operates without cookies, tracking pixels, analytics tools, login systems, or any form of data collection.</p>
<h2>2. Third Parties</h2>
<p>The App does not integrate or use any third-party SDKs, analytics services, advertising networks, or other external tools that could collect data.</p>
<p>Standard iOS system behaviors (such as temporary caching by WKWebView for performance) may occur locally on your device, but no such data is sent to us or any third party.</p>
<h2>3. Children's Privacy</h2>
<p>The App is not directed to children under the age of 13 (or 16 in certain jurisdictions). We do not knowingly collect personal information from children.</p>
<h2>4. Changes to This Privacy Policy</h2>
<p>We may update this Privacy Policy from time to time. The updated version will be posted on this page with a revised "Last updated" date. Continued use of the App after such changes constitutes your acceptance of the revised policy.</p>
<h2>5. Contact Us</h2>
<p>If you have any questions about this Privacy Policy, please contact the developer at: bison (via appropriate App Store or website contact method).</p>
<p>This Privacy Policy is provided in compliance with Apple App Store requirements and applicable global privacy laws for regions outside mainland China.</p>
</body>
</html>
`;

// ====================== 服务条款完整 HTML ======================
const termsHtml = `
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Terms of Service - renpy HHG</title>
  <style>
    body {
      margin: 0;
      padding: 40px 20px;
      background-color: #000000;
      color: #ffffff;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      line-height: 1.6;
      max-width: 800px;
      margin: 0 auto;
    }
    h1, h2 { color: #ffffff; }
    a { color: #4da6ff; text-decoration: none; }
    a:hover { text-decoration: underline; }
    .last-updated { font-style: italic; color: #cccccc; }
  </style>
</head>
<body>
<h1>Terms of Service</h1>
<p class="last-updated">Last updated: February 15, 2026</p>
<p>These Terms of Service ("Terms") govern your access to and use of the renpy HHG mobile application ("App") developed by bison ("we", "us", or "our"), an individual developer. By downloading, installing, or using the App, you agree to be bound by these Terms.</p>
<h2>1. Description of the App</h2>
<p>The renpy HHG App is a free, non-commercial web viewer application that loads and displays publicly available content exclusively from the website http://gamingforever.win/. The App does not provide any additional functionality, accounts, payments, advertisements, or user-generated content features.</p>
<h2>2. License</h2>
<p>We grant you a limited, non-exclusive, non-transferable, revocable license to use the App solely for personal, non-commercial purposes in accordance with these Terms and all applicable laws.</p>
<h2>3. User Obligations</h2>
<p>You agree not to:</p>
<ul>
  <li>Use the App for any unlawful purpose or in violation of any applicable law;</li>
  <li>Attempt to reverse engineer, decompile, disassemble, or derive source code from the App;</li>
  <li>Interfere with the operation of the App or the hosted website;</li>
  <li>Distribute, sell, rent, or sublicense the App;</li>
  <li>Use automated means to access or scrape content from the hosted website beyond normal viewing.</li>
</ul>
<h2>4. Intellectual Property</h2>
<p>All content displayed via the App belongs to its respective owners. The App itself, including its design and code (excluding the loaded web content), is owned by bison. You acquire no ownership rights by using the App.</p>
<h2>5. No Warranties; Limitation of Liability</h2>
<p>THE APP IS PROVIDED "AS IS" AND "AS AVAILABLE" WITHOUT WARRANTIES OF ANY KIND, EXPRESS OR IMPLIED. WE DISCLAIM ALL WARRANTIES, INCLUDING BUT NOT LIMITED TO MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT.</p>
<p>TO THE MAXIMUM EXTENT PERMITTED BY LAW, BISON SHALL NOT BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES ARISING FROM YOUR USE OF THE APP, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
<h2>6. Termination</h2>
<p>We may terminate or suspend your access to the App at any time, without notice or liability, for any reason, including breach of these Terms.</p>
<h2>7. Governing Law</h2>
<p>These Terms shall be governed by the laws of Ontario, Canada, without regard to conflict of law principles. Any disputes shall be resolved exclusively in the courts of Toronto, Ontario.</p>
<h2>8. Changes to These Terms</h2>
<p>We may revise these Terms at any time. The updated version will be posted here with a revised "Last updated" date. Your continued use of the App after such changes constitutes acceptance.</p>
<h2>9. Scope of Use</h2>
<p>This Ren'Py HHG application is a free, ad-free app intended for personal use only. It must not be used for any commercial purposes.</p>
<h2>10. Contact Us</h2>
<p>If you have any questions about these Terms, please contact the developer at: bison (via appropriate App Store or website contact method).</p>
<p>These Terms apply globally, excluding users in mainland China.</p>
</body>
</html>
`;

// ====================== 帮助页面 HTML（英文，正文来自 help.txt） ======================
const helpHtml = `
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Help - renpy HHG</title>
  <style>
    body {
      margin: 0;
      padding: 40px 20px;
      background: #0d001a;
      color: #ffffff;
      font-family: system-ui, -apple-system, sans-serif;
      line-height: 1.6;
      min-height: 100vh;
    }
    .container {
      max-width: 800px;
      margin: 0 auto;
    }
    h1 {
      font-size: 3rem;
      margin-bottom: 0.5em;
      background: linear-gradient(90deg, #9f7aea, #d6bcfa, #a3e635);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      text-align: center;
    }
    .content {
      font-size: 1.1rem;
      color: #e0e0ff;
      background: rgba(0,0,0,0.3);
      padding: 2rem;
      border-radius: 12px;
      white-space: pre-wrap;
      word-wrap: break-word;
      line-height: 1.7;
      border: 1px solid rgba(255,255,255,0.08);
      min-height: 300px;
    }
    .back-btn {
      display: inline-block;
      margin: 2.5rem 0 1rem;
      padding: 12px 32px;
      background: linear-gradient(90deg, #4da6ff, #80e1ff);
      color: white;
      text-decoration: none;
      border-radius: 8px;
      font-weight: bold;
      transition: all 0.2s;
    }
    .back-btn:hover {
      transform: scale(1.05);
      opacity: 0.9;
    }
    .footer {
      margin-top: 3rem;
      text-align: center;
      color: #888;
      font-size: 0.95rem;
    }
    .error { color: #ff6b6b; text-align: center; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Help / Usage Guide</h1>

    <div class="content" id="helpContent">
      Loading content from help.txt...
    </div>

    <a href="/" class="back-btn">← Back to Home</a>

    <div class="footer">
      <p>renpy HHG • Last updated: April 2026</p>
    </div>
  </div>

  <script>
    window.addEventListener('load', async () => {
      const el = document.getElementById('helpContent');
      try {
        const res = await fetch('/help.txt');
        if (!res.ok) throw new Error('Help file not found');
        const text = await res.text();
        el.textContent = text.trim() || 'Help content is empty.';
      } catch (err) {
        el.className = 'content error';
        el.textContent = 'Failed to load help content.\\nPlease make sure log/help.txt exists.';
      }
    });
  </script>
</body>
</html>
`;

// ====================== 服务器逻辑 ======================
const server = http.createServer((req, res) => {
  const url = req.url;
  const method = req.method;

  // 处理留言提交
  if (method === 'POST' && url === '/') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', () => {
      const params = new URLSearchParams(body);
      const email = (params.get('email') || '').trim();
      const message = (params.get('message') || '').trim();

      if (!email || !message) {
        res.writeHead(400, { 'Content-Type': 'text/plain' });
        res.end('Missing email or message');
        return;
      }

      const timestamp = new Date().toISOString().replace('T', ' ').substring(0, 19);
      const line = `${timestamp} | ${email} | ${message.replace(/\n/g, ' ')}\n`;

      fs.appendFile(messageFile, line, err => {
        if (err) {
          console.error('Failed to save message:', err);
          res.writeHead(500);
          res.end('Server error');
        } else {
          res.writeHead(200);
          res.end('OK');
        }
      });
    });
    return;
  }

  // 帮助页面正文文件
  if (url === '/help.txt') {
    const helpPath = path.join(logDir, 'help.txt');
    if (fs.existsSync(helpPath)) {
      fs.readFile(helpPath, 'utf8', (err, data) => {
        if (err) {
          res.writeHead(500, { 'Content-Type': 'text/plain' });
          res.end('Error reading help file');
          return;
        }
        res.writeHead(200, { 
          'Content-Type': 'text/plain; charset=utf-8',
          'Cache-Control': 'no-cache'
        });
        res.end(data);
      });
    } else {
      res.writeHead(404, { 'Content-Type': 'text/plain' });
      res.end('help.txt not found');
    }
    return;
  }

  // 页面路由
  if (url === '/' || url === '' || url === '/index.html') {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(homeHtml);
    return;
  }

  if (url === '/help' || url === '/help.html') {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(helpHtml);
    return;
  }

  if (url === '/privacy' || url === '/privacy.html') {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(privacyHtml);
    return;
  }

  if (url === '/terms' || url === '/terms.html') {
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    res.end(termsHtml);
    return;
  }

  // 404
  res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
  res.end('404 Not Found');
});

const PORT = process.env.PORT || 8080;
server.listen(PORT, '127.0.0.1', () => {
  console.log(`✅ 服务器已启动于端口 ${PORT}`);
  console.log(`首页 → http://localhost`);
  console.log(`帮助页面 → http://localhost/help`);
  console.log(`隐私政策 → http://localhost/privacy`);
  console.log(`服务条款 → http://localhost/terms`);
  console.log(`留言文件 → ${messageFile}`);
  console.log(`帮助内容文件 → ${path.join(logDir, 'help.txt')}`);
}).on('error', (err) => {
  if (err.code === 'EACCES') {
    console.error('无法绑定 80 端口，需要权限');
    console.error('建议执行：sudo setcap cap_net_bind_service=+ep $(which node)');
  } else if (err.code === 'EADDRINUSE') {
    console.error('80 端口已被占用');
  } else {
    console.error('启动失败:', err.message);
  }
  process.exit(1);
});