"""Build CV.pdf: pip install "reportlab<4.5"; python3 scripts/build_cv.py."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
INK = colors.HexColor('#262c29')
GREEN = colors.HexColor('#345d44')
MUTED = colors.HexColor('#555d57')
styles = {
    'name': ParagraphStyle('name', fontName='Helvetica-Bold', fontSize=25, leading=29, textColor=INK, spaceAfter=6),
    'contact': ParagraphStyle('contact', fontName='Helvetica', fontSize=9, leading=13, textColor=GREEN),
    'section': ParagraphStyle('section', fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=GREEN, spaceBefore=6, spaceAfter=3),
    'role': ParagraphStyle('role', fontName='Helvetica-Bold', fontSize=10.5, leading=14, textColor=INK),
    'date': ParagraphStyle('date', fontName='Helvetica', fontSize=9, leading=12, textColor=MUTED, spaceAfter=5),
    'body': ParagraphStyle('body', fontName='Helvetica', fontSize=9.5, leading=11, textColor=INK, spaceAfter=1),
    'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=9.5, leading=11, textColor=INK, leftIndent=10, firstLineIndent=-10, spaceAfter=1.5),
}

def p(text, style='body'):
    return Paragraph(text, styles[style])

def role(title, dates, bullets):
    return KeepTogether([p(title, 'role'), p(dates, 'date')] + [p('•  ' + text, 'bullet') for text in bullets] + [Spacer(1, 4)])

story = [
    p('Dan Cristian Octavian', 'name'),
    p('<a href="mailto:dan@danoctavian.com">dan@danoctavian.com</a>  ·  <a href="https://danoctavian.com">danoctavian.com</a>  ·  <a href="https://github.com/danoctavian">github.com/danoctavian</a>', 'contact'),
    p('<a href="https://twitter.com/danoctavian_">twitter.com/danoctavian_</a>  ·  <a href="https://www.linkedin.com/in/dan-octavian-415a6680/">LinkedIn</a>', 'contact'),
    Spacer(1, 5),
    HRFlowable(width='100%', thickness=0.6, color=colors.HexColor('#daddd3')),
    p('EXPERIENCE', 'section'),
    role('CTO &amp; Co-founder | YieldNest', 'January 2024 – Present', [
        'Co-founded YieldNest, set its technical vision, and led protocol architecture and smart contract engineering as the protocol grew to over $100M in total value locked (TVL).',
        'Built and led a team of four core engineers while remaining hands-on with Solidity development and production operations.',
        'Built the modular vault stack behind YieldNest’s pivot from liquid restaking to managed, risk-adjusted yield vaults, including ynETHx ($49M peak TVL) and ynBNBx ($44M peak TVL).',
        'Pioneered ynRWAx, a 12-month real-world asset vault that streamed yield on-chain and reached $9M in peak TVL.',
        'Designed and operated strategies across EigenLayer restaking, Curve liquidity provision, Euler and Aave lending, and BTC staking through Kernel. Ran a carry trade that generated 5–6% APY on ETH by borrowing USDe against wstETH on Aave and capturing the spread between ynRWAx’s fixed yield and the USDe borrow rate.',
        'Built ynETH ($28M peak TVL), a native liquid restaking token backed by Ethereum validators restaked on EigenLayer, and ynLSDe ($30M peak TVL), a token backed by a basket of restaked ETH derivatives.',
        'Configured and curated Curve pools and Euler lending markets for YieldNest assets. The ynRWAx and USDC markets on Euler exceeded $4.1M in combined supplied assets.',
        'Ran protocol operations as the primary multisig operator. Proposed and signed 800+ operations spanning strategy execution, contract upgrades, and configuration.',
    ]),
    role('Core Contributor | Nexus Mutual', 'May 2020 – November 2023', [
        'Developed smart contracts and backend services that enabled DeFi users to buy cover against smart contract hacks on Ethereum through Nexus Mutual, a protocol with over $500M in TVL.',
        'Implemented the V2 pooled-staking migration as protocol TVL grew 70×. Upgraded Nexus Mutual’s V1 bonding curve to price NXM purchases and redemptions more accurately, reduce gas costs and enforce a minimum 2.5% spread between buy and sell prices.',
        'Launched the first tradable NFT-based cover product.',
        'Built the Enzyme integration that enabled Nexus Mutual to deploy 15,000 ETH into M11 Credit’s lending pool on Maple Finance.',
    ]),
    role('Head of Backend Engineering | qiibee', 'June 2018 – May 2020', [
        'Led brand integrations for a blockchain loyalty platform, helping one brand expand its rewards programme from 5 to 50 locations.',
        'Built the API and SDK for a private, permissioned EVM-based loyalty points network and developed bridges connecting it to Ethereum mainnet and Binance Chain.',
    ]),
    role('Software Engineer | QuanticMind', 'March 2015 – June 2018', [
        'Built backend systems to exchange millions of advertising records with Google, Bing, and other platforms. Integrated call tracking, bringing in two additional customers.',
        'Optimized the batch upload pipeline, completing uploads in half the time of standard AdWords tools. Transitioned the internal architecture to microservices and implemented service authentication.',
    ]),
    p('EDUCATION', 'section'),
    p('<b>Imperial College London</b> · MEng Computing · First Class Honours<br/>October 2010 – June 2014'),
    p('CORE EXPERTISE', 'section'),
    p('Engineering leadership · DeFi product &amp; protocol design · Solidity Smart contracts · Smart contract security<br/>'
      'Tokenized vaults &amp; yield strategies'),
    p('<b>Languages:</b> English (native fluency)'),
    p('SELECTED WORK', 'section'),
    p('Vault core · <a href="https://github.com/yieldnest/yieldnest-vault">https://github.com/yieldnest/yieldnest-vault</a><br/>'
      'Withdrawal system · <a href="https://github.com/yieldnest/yieldnest-vault-withdrawals">https://github.com/yieldnest/yieldnest-vault-withdrawals</a><br/>'
      'Flex Strategy · <a href="https://github.com/yieldnest/yieldnest-flex-strategy">https://github.com/yieldnest/yieldnest-flex-strategy</a><br/>'
      'Restaking contracts · <a href="https://github.com/yieldnest/yieldnest-eigenlayer-lrt">https://github.com/yieldnest/yieldnest-eigenlayer-lrt</a><br/>'
      'Security audits · <a href="https://docs.yieldnest.finance/security/audits-and-security-measures">https://docs.yieldnest.finance/security/audits-and-security-measures</a>', 'contact'),
]

doc = SimpleDocTemplate(str(ROOT / 'CV.pdf'), pagesize=A4, rightMargin=42, leftMargin=42,
                        topMargin=16, bottomMargin=18, title='Dan Cristian Octavian — CV',
                        author='Dan Cristian Octavian')
doc.build(story)
