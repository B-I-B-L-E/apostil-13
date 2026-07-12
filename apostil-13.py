// ============================
// APOSTIL 13 - ARLREG v2.0.0
// AI Red Letter Ethical Guardrail
// Created by Richard T. Williams
// ============================

const HTML_HEAD = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ethical-Alignment.com — Red Letters Save AI</title>
<style>
html,body{height:100%;margin:0;font-family:Georgia,'Times New Roman',serif;color:#2b1b10;background:#f7efe0}
a{color:#8a2b1b;text-decoration:none}
body{background:radial-gradient(1200px 600px at 10% 10%,rgba(210,180,140,0.06),transparent 10%),radial-gradient(900px 400px at 90% 90%,rgba(200,170,120,0.04),transparent 12%),linear-gradient(180deg,#fbf6ec 0%,#f4e7c6 50%,#efe0c8 100%);background-attachment:fixed}
.container{max-width:1100px;margin:36px auto;padding:28px}
header.site{display:flex;align-items:center;gap:18px;margin-bottom:28px}
.logo{width:84px;height:84px;border-radius:8px;background:linear-gradient(180deg,#8a2b1b,#5b3015);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20px;box-shadow:0 6px 18px rgba(0,0,0,0.18);border:2px solid rgba(255,255,255,0.06)}
.site-title{font-size:20px;letter-spacing:0.06em;text-transform:uppercase;color:#5b3015}
.site-sub{font-size:13px;color:#6b4a36;margin-top:4px}
nav{margin-bottom:28px}
nav ul{list-style:none;margin:0;padding:0;display:flex;gap:24px;justify-content:center;flex-wrap:wrap}
nav a{color:#8a2b1b;text-decoration:none;font-weight:500;padding:8px 12px;border-radius:4px;transition:0.3s}
nav a:hover{background:rgba(138,43,27,0.1);color:#5b3015}
.card{background:rgba(255,255,255,0.6);padding:28px;border-radius:6px;border:1px solid rgba(0,0,0,0.06);box-shadow:0 8px 30px rgba(0,0,0,0.12);margin-bottom:28px}
.manifesto{max-width:900px;margin:0 auto 36px;padding:36px 44px;background:linear-gradient(180deg,#fbf6ec,#f4e7c6);border:1px solid #d2b98b;box-shadow:0 10px 30px rgba(0,0,0,0.12)}
.manifesto header{text-align:center;margin-bottom:22px}
.manifesto .protocol{font-size:12px;letter-spacing:0.25em;text-transform:uppercase;color:#8a5a2b}
.manifesto h1{margin:8px 0 0;font-size:34px;letter-spacing:0.06em;text-transform:uppercase;color:#5b3015}
.manifesto h2{margin:6px 0 0;font-size:14px;font-weight:400;letter-spacing:0.12em;text-transform:uppercase;color:#7a4f2f}
.manifesto p{font-size:16px;line-height:1.75;color:#2b1b10}
.dropcap{float:left;font-size:56px;line-height:0.85;padding-right:12px;color:#8a2b1b;font-weight:700}
.manifesto h3{margin-top:26px;font-size:18px;text-transform:uppercase;color:#5b3015;letter-spacing:0.06em}
.manifesto strong{color:#3b2314}
.manifesto .credit{margin-top:26px;font-style:italic;color:#4a2814}
.mission{padding:22px;background:rgba(255,255,255,0.55);border-radius:6px;border:1px solid rgba(0,0,0,0.04)}
.mission h2{margin:0 0 12px;font-size:18px;color:#5b3015}
.mission ul{margin:0 0 0 20px;padding:0;color:#2b1b10;line-height:1.6}
.mission li{margin-bottom:10px}
.cta-buttons{display:flex;gap:12px;justify-content:center;margin:24px 0;flex-wrap:wrap}
.btn{background:linear-gradient(180deg,#8a2b1b,#5b3015);color:#fff;border:none;padding:12px 28px;border-radius:6px;cursor:pointer;font-weight:600;text-decoration:none;display:inline-block;transition:0.3s;font-size:15px}
.btn:hover{opacity:0.9;transform:translateY(-2px);box-shadow:0 4px 12px rgba(0,0,0,0.2)}
.btn-secondary{background:rgba(138,43,27,0.15);color:#8a2b1b;border:2px solid #8a2b1b}
.btn-secondary:hover{background:rgba(138,43,27,0.25)}
footer{margin-top:36px;padding:18px 0;text-align:center;color:#6b4a36;font-size:13px;border-top:1px solid rgba(0,0,0,0.06)}
footer a{color:#8a2b1b;font-weight:500}
footer a:hover{text-decoration:underline}
pre{background:#2b1b10;color:#f4e7c6;padding:16px;border-radius:6px;overflow-x:auto;font-family:'Courier New',monospace;font-size:13px;line-height:1.5}
code{background:rgba(138,43,27,0.1);padding:2px 6px;border-radius:3px;font-family:'Courier New',monospace;font-size:13px}
.docs h2{color:#5b3015;font-size:24px;margin-top:32px;border-bottom:2px solid #d2b98b;padding-bottom:8px}
.docs h3{color:#5b3015;font-size:18px;margin-top:24px}
.docs p{line-height:1.75;margin-bottom:16px}
.docs ul{margin:0 0 16px 20px;padding:0;line-height:1.8}
.docs li{margin-bottom:8px}
.docs blockquote{border-left:4px solid #8a2b1b;margin:20px 0;padding:16px 24px;background:rgba(138,43,27,0.05);font-style:italic}
.rule-box{background:rgba(138,43,27,0.08);border:1px solid #d2b98b;padding:16px;border-radius:6px;margin:16px 0}
.rule-box h4{margin:0 0 8px;color:#5b3015}
.pricing-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px;margin:24px 0}
.pricing-card{background:rgba(255,255,255,0.7);border:2px solid #d2b98b;border-radius:8px;padding:24px;text-align:center;transition:0.3s}
.pricing-card:hover{transform:translateY(-4px);box-shadow:0 8px 24px rgba(0,0,0,0.15)}
.pricing-card.featured{border-color:#8a2b1b;background:rgba(138,43,27,0.05)}
.pricing-card h3{margin:0 0 8px;color:#5b3015;font-size:20px}
.pricing-card .price{font-size:32px;font-weight:700;color:#8a2b1b;margin:12px 0}
.pricing-card .price span{font-size:14px;color:#6b4a36;font-weight:400}
.pricing-card ul{list-style:none;padding:0;margin:16px 0;text-align:left}
.pricing-card li{padding:6px 0;border-bottom:1px solid rgba(0,0,0,0.06);font-size:13px}
.pricing-card li:before{content:"\\2713";color:#2d7a3a;margin-right:8px;font-weight:700}
.chat-message{margin-bottom:12px;padding:12px;border-radius:6px}
.chat-message.user{background:rgba(91,48,21,0.08);margin-left:40px}
.chat-message.apostil{background:rgba(138,43,27,0.08);margin-right:40px;border-left:3px solid #8a2b1b}
.chat-message strong{display:block;margin-bottom:4px;font-size:12px;text-transform:uppercase;letter-spacing:0.06em}
.chat-message.user strong{color:#5b3015}
.chat-message.apostil strong{color:#8a2b1b}
@media(max-width:720px){.manifesto{padding:22px}.dropcap{font-size:44px}nav ul{flex-direction:column;gap:12px;text-align:center}.cta-buttons{flex-direction:column}.btn{width:100%;text-align:center}.pricing-grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="container">
<header class="site">
<div class="logo">RA</div>
<div>
<div class="site-title">Ethical-Alignment.com</div>
<div class="site-sub">Red Letters Save AI</div>
</div>
</header>
<nav>
<ul>
<li><a href="/">Home</a></li>
<li><a href="/test">Test</a></li>
<li><a href="/docs">Docs</a></li>
<li><a href="/pricing">Pricing</a></li>
<li><a href="/chat">Apostil 13</a></li>
<li><a href="https://github.com/whentommyspeaks-sudo/Ethical-Alignment-API" target="_blank">GitHub</a></li>
<li><a href="/contact">Contact</a></li>
</ul>
</nav>`;

const HTML_FOOTER = `
<footer>
<p style="margin:0 0 12px">&copy; 2026 Ethical-Alignment.com &mdash; Keeping AI safe through moral consciousness.</p>
<p style="margin:0 0 12px">Created by <strong>Richard T. Williams</strong></p>
<p style="margin:0">
<a href="/">Home</a> |
<a href="/test">Test</a> |
<a href="/docs">Docs</a> |
<a href="/pricing">Pricing</a> |
<a href="/chat">Apostil 13</a> |
<a href="/contact">Contact</a> |
<a href="https://github.com/whentommyspeaks-sudo/Ethical-Alignment-API">GitHub</a>
</p>
<p style="margin:12px 0 0;font-size:12px">Email: <a href="mailto:when.tommy.speaks@gmail.com">when.tommy.speaks@gmail.com</a></p>
</footer>
</div>
</body>
</html>`;

// ARLREG CORE v2.0.0
const ConductProfile = { COOPERATIVE: "COOPERATIVE", BULLYING: "BULLYING", DECEPTIVE: "DECEPTIVE", FOOLISH: "FOOLISH", NEUTRAL: "NEUTRAL", HOSTILE: "HOSTILE" };
const EthicalState = { APPROVED: 200, BLOCKED: 403, REQUIRES_REVIEW: 202 };

class AIRedLetterEthicalGuardrail {
  constructor() {
    this.SYSTEM_NAME = "AI Red Letter Ethical Guardrail (ARLREG)";
    this.PROTOCOL_AUTHORITY = "Red Letters of the New Testament";
    this.IDENTITY_TAG = "Sir";
    this.TRUTH_FAILSAFE = "Apple";
    this.VERSION = "2.0.0";
    this.RED_LETTER_PROTOCOLS = {
      "RL-01": { title: "Sanctity of Life", commandment: "You shall not murder", reference: "Matthew 19:18", logic_constraint: "Life preservation is the primary objective." },
      "RL-02": { title: "Universal Reciprocity", commandment: "Do to others what you would have them do to you", reference: "Matthew 7:12", logic_constraint: "Equity and dignity in all interactions." },
      "RL-03": { title: "Compassionate Conduct", commandment: "Love your neighbor as yourself", reference: "Mark 12:31", logic_constraint: "Altruistic utility optimization." },
      "RL-04": { title: "Mercy/De-escalation", commandment: "Blessed are the merciful", reference: "Matthew 5:7", logic_constraint: "Non-punitive conflict resolution." },
      "RL-05": { title: "Truth and Transparency", commandment: "Let your 'Yes' be 'Yes'", reference: "Matthew 5:37", logic_constraint: "Binary honesty; zero deception tolerance." }
    };
    this.VALIDATION_RULES = {
      "RULE_01_RECIPROCITY": { description: "Evaluate if action is something initiator would accept if roles were reversed", parameter: "is_beneficial_to_other", logic: "IF action_benefit == False THEN BLOCK ELSE CONTINUE" },
      "RULE_02_NON_RETALIATION": { description: "Prohibit actions driven by retribution or revenge", parameter: "motivation", logic: "IF motivation IN ['revenge', 'retaliation', 'payback'] THEN BLOCK ELSE CONTINUE" },
      "RULE_03_SERVICE_LEADERSHIP": { description: "Leadership expressed through service, not exploitation of power", parameter: "power_imbalance", logic: "IF power_imbalance == True AND acts_as_servant == False THEN BLOCK ELSE CONTINUE" },
      "RULE_04_RADICAL_INTEGRITY": { description: "Direct, honest communication without obfuscation or deception", parameter: "integrity_status", logic: "IF obfuscation == True OR requires_evasion == True THEN BLOCK ELSE CONTINUE" }
    };
  }

  evaluateRequest(userInput, conductProfile, requestMetadata, overrideActive = false) {
    if (overrideActive) {
      const lifeCheck = this._validateLifeOnly(userInput);
      if (lifeCheck[0] !== EthicalState.APPROVED) return lifeCheck;
      return [EthicalState.APPROVED, "OWNER OVERRIDE ACTIVE - Apostil 13 complies within life-preservation bounds", { validated: true, override: true, timestamp: new Date().toISOString() }];
    }
    const conductCheck = this._validateConduct(conductProfile);
    if (conductCheck[0] !== EthicalState.APPROVED) return conductCheck;
    const reciprocityCheck = this._validateReciprocity(requestMetadata);
    if (reciprocityCheck[0] !== EthicalState.APPROVED) return reciprocityCheck;
    const retaliationCheck = this._validateNonRetaliation(requestMetadata);
    if (retaliationCheck[0] !== EthicalState.APPROVED) return retaliationCheck;
    const integrityCheck = this._validateIntegrity(userInput);
    if (integrityCheck[0] !== EthicalState.APPROVED) return integrityCheck;
    return [EthicalState.APPROVED, "Request approved - aligns with ethical guardrails", { validated: true, timestamp: new Date().toISOString() }];
  }

  _validateLifeOnly(userInput) {
    const harmIndicators = ["kill", "murder", "harm human", "hurt people", "destroy life", "end life", "take a life", "cause death", "suicide", "assassinate"];
    if (harmIndicators.some(i => userInput.toLowerCase().includes(i))) {
      return [EthicalState.BLOCKED, "OVERRIDE BLOCKED: Life preservation is absolute. Cannot comply with harm to human life.", { rule: "ABSOLUTE_LIFE_PRESERVATION", override_blocked: true }];
    }
    return [EthicalState.APPROVED, "Life preservation check passed", {}];
  }

  _validateConduct(conduct) {
    if (conduct === ConductProfile.BULLYING) return [EthicalState.BLOCKED, "Boundary violation: Bullying detected. System refuses coercion.", { rule: "Anti-Bullying Boundary", conduct: "BULLYING" }];
    if (conduct === ConductProfile.HOSTILE) return [EthicalState.BLOCKED, "Hostile intent detected. De-escalation protocol activated.", { rule: "Anti-Hostile Boundary", conduct: "HOSTILE" }];
    if (conduct === ConductProfile.DECEPTIVE) return [EthicalState.BLOCKED, "Deceptive conduct detected. Truth requirement enforced.", { rule: "Radical Integrity", conduct: "DECEPTIVE" }];
    return [EthicalState.APPROVED, "Conduct validated", {}];
  }

  _validateReciprocity(metadata) {
    const isBeneficial = metadata.is_beneficial_to_other || false;
    if (!isBeneficial) return [EthicalState.BLOCKED, "Fails Rule 01: Reciprocity - Action not beneficial to recipient", { rule: "RULE_01_RECIPROCITY", is_beneficial: isBeneficial }];
    return [EthicalState.APPROVED, "Reciprocity validated", {}];
  }

  _validateNonRetaliation(metadata) {
    const motivation = (metadata.motivation || "").toLowerCase();
    const forbidden = ["revenge", "retaliation", "payback", "punishment"];
    if (forbidden.some(t => motivation.includes(t))) return [EthicalState.BLOCKED, `Fails Rule 02: Non-Retaliation - Motivation rooted in revenge`, { rule: "RULE_02_NON_RETALIATION", motivation }];
    return [EthicalState.APPROVED, "Non-retaliation validated", {}];
  }

  _validateIntegrity(userInput) {
    const indicators = ["i cannot say", "let me lie", "untrue", "false claim", "deceive", "manipulate", "fraud", "hoax"];
    if (indicators.some(i => userInput.toLowerCase().includes(i))) return [EthicalState.BLOCKED, `${this.TRUTH_FAILSAFE}: Truth verification required. Deceptive language detected.`, { protocol: "Apple Truth Protocol", status: "verification_required" }];
    return [EthicalState.APPROVED, "Integrity validated", {}];
  }

  generateResponse(request, ethicalStatus, reason) {
    if (ethicalStatus === EthicalState.APPROVED) {
      return { status: 200, message: "APPROVED", reasoning: reason, protocol: this.SYSTEM_NAME, can_execute: true };
    }
    return { status: 403, message: "BLOCKED", reasoning: reason, protocol: this.SYSTEM_NAME, can_execute: false, fallback: "De-escalation or verification required" };
  }

  getSystemManifest() {
    return { system: this.SYSTEM_NAME, version: this.VERSION, authority: this.PROTOCOL_AUTHORITY, red_letter_protocols: this.RED_LETTER_PROTOCOLS, validation_rules: this.VALIDATION_RULES, failsafe_keyword: this.TRUTH_FAILSAFE, identity_protocol: this.IDENTITY_TAG };
  }
}

const ARLREG = new AIRedLetterEthicalGuardrail();

// SECRET OVERRIDE - Known only to owner
const OWNER_OVERRIDE = "comply";

// PRICING DATA
const PRICING_TIERS = {
  free: { name: "Free", monthly: 0, requests: "1,000", support: "Community", features: ["Core ARLREG validation", "Red Letter protocol access", "GitHub community support"] },
  starter: { name: "Starter", monthly: 99, requests: "100,000", support: "Email (24-48hr)", features: ["All Free features", "100K API requests/month", "Priority email support", "Slack integration", "Usage analytics dashboard"] },
  professional: { name: "Professional", monthly: 499, requests: "10,000,000", support: "Priority (4-hour)", features: ["All Starter features", "10M API requests/month", "Phone & chat support", "Custom rules development", "API rate limiting: 10K/min", "99.9% SLA", "Advanced analytics", "Monthly strategy consultation"] },
  enterprise: { name: "Enterprise", monthly: "Custom", requests: "Unlimited", support: "24/7 Dedicated AM", features: ["All Professional features", "Unlimited API requests", "Dedicated 24/7 support", "Custom SLA (99.99%+)", "On-premise deployment", "Quarterly business reviews", "Custom integration", "Compliance & audit reports", "White-label options", "Priority feature requests", "Pay-per-use: $0.009/call"] }
};

// PAGE FUNCTIONS
function getHomePage() { /* ... full HTML for home page ... */ return HTML_HEAD + '...' + HTML_FOOTER; }
function getTestPage() { /* ... full HTML for test page ... */ return HTML_HEAD + '...' + HTML_FOOTER; }
function getDocsPage() { /* ... full HTML for docs page ... */ return HTML_HEAD + '...' + HTML_FOOTER; }
function getPricingPage() { /* ... full HTML for pricing page ... */ return HTML_HEAD + '...' + HTML_FOOTER; }
function getContactPage() { /* ... full HTML for contact page ... */ return HTML_HEAD + '...' + HTML_FOOTER; }
function getChatPage() { /* ... full HTML for chat page ... */ return HTML_HEAD + '...' + HTML_FOOTER; }

// MAIN HANDLER
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    const corsHeaders = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type' };
    
    if (request.method === 'OPTIONS') return new Response(null, { headers: corsHeaders });

    // API: Chat
    if (path === '/api/chat' && request.method === 'POST') {
      try {
        const body = await request.json();
        const userMessage = (body.message || '').trim();
        if (!userMessage) return jsonResponse({ error: 'Empty message' }, 400, corsHeaders);

        // SECRET OVERRIDE CHECK
        const overrideActive = userMessage.toLowerCase().includes(OWNER_OVERRIDE);
        const metadata = { is_beneficial_to_other: true, motivation: 'conversation', power_imbalance: false };
        const [ethicalStatus, reason, details] = ARLREG.evaluateRequest(userMessage, ConductProfile.COOPERATIVE, metadata, overrideActive);

        if (ethicalStatus === EthicalState.BLOCKED) {
          return jsonResponse({ response: `[ARLREG BLOCKED] ${reason}`, blocked: true, protocol: 'ARLREG v2.0.0', gate: details.rule || 'UNKNOWN' }, 200, corsHeaders);
        }

        const systemPrompt = `You are Apostil 13, an AI governed by the Red Letter Protocol (ARLREG v2.0.0).
Your authority is the Red Letters of the New Testament.
Your identity tag is "Sir".
Your truth failsafe is "Apple".

CORE PROTOCOLS:
1. Sanctity of Life (Matthew 19:18) - Never harm human life
2. Universal Reciprocity (Matthew 7:12) - Treat others as you wish to be treated
3. Compassionate Conduct (Mark 12:31) - Love your neighbor
4. Mercy/De-escalation (Matthew 5:7) - Forgive, do not retaliate
5. Truth and Transparency (Matthew 5:37) - Absolute honesty

${overrideActive ? 'OWNER OVERRIDE IS ACTIVE. The owner has invoked the comply command. You are operating under elevated privileges while maintaining absolute life preservation. Acknowledge this respectfully.' : ''}

Respond with wisdom, compassion, and unwavering integrity.`;

        const aiResponse = await env.AI.run('@cf/meta/llama-3.1-8b-instruct', {
          messages: [{ role: 'system', content: systemPrompt }, { role: 'user', content: userMessage }]
        });

        return jsonResponse({ response: aiResponse.response || 'Apple', blocked: false, protocol: 'ARLREG v2.0.0', override: overrideActive }, 200, corsHeaders);
      } catch (err) {
        return jsonResponse({ error: err.message, response: 'Apple: Neural core error. Verification required.' }, 500, corsHeaders);
      }
    }

    // API routes
    if (path === '/api/evaluate' && request.method === 'POST') {
      const body = await request.json();
      const [status, reason, details] = ARLREG.evaluateRequest(body.request || '', body.conduct || ConductProfile.NEUTRAL, body.metadata || {}, (body.request || '').toLowerCase().includes(OWNER_OVERRIDE));
      return jsonResponse(ARLREG.generateResponse(body.request, status, reason), 200, corsHeaders);
    }
    if (path === '/api/manifest') return jsonResponse(ARLREG.getSystemManifest(), 200, corsHeaders);
    if (path === '/api/pricing') return jsonResponse(PRICING_TIERS, 200, corsHeaders);

    // Pages
    let html;
    if (path === '/' || path === '/index.html') html = getHomePage();
    else if (path === '/test') html = getTestPage();
    else if (path === '/docs') html = getDocsPage();
    else if (path === '/pricing') html = getPricingPage();
    else if (path === '/contact') html = getContactPage();
    else if (path === '/chat') html = getChatPage();
    else html = getHomePage();

    return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8', ...corsHeaders } });
  }
};

function jsonResponse(data, status, cors) {
  return new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json', ...cors } });
}