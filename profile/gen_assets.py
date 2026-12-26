"""Gera os SVGs fixos do perfil (cabeçalho, títulos, cards e rodapé).

Mudou um texto ou projeto? Edite aqui e rode:  python profile/gen_assets.py
Os cards de atividade ficam em gen_stats.py.
"""

from theme import (BLACK, CHIP, DEEP, FAINT, LINE, ROYAL, SKY, SOFT, W, esc,
                   frame, measure, paragraph, prompt, rule, save, text)

NAME = "Lucas Levingston"
ROLE = "Desenvolvedor Full-Stack"
TAGLINE = "Produtos web completos com React, Next.js e Node.js"
PLACE = "Patos (PB), Brasil · trabalho remoto"

ABOUT = (
    "Desenvolvedor Full-Stack em Patos (PB), com foco em front-end. Trabalho como "
    "Desenvolvedor Front-End na AI/R e atuo como freelancer full-stack desde 2023. "
    "Formado em Ciência da Computação pela UEPB e pós-graduado em Desenvolvimento "
    "Web pela Faculeste."
)
HIGHLIGHTS = [
    "TypeScript de ponta a ponta",
    "Clean Code, SOLID e testes",
    "Interfaces acessíveis",
    "Deploy automatizado",
]

SERVICES = [
    ("web", "Aplicações web", "Interfaces rápidas e responsivas com React, Next.js e design system."),
    ("api", "APIs e back-end", "Node.js com Fastify ou Express, documentação e banco de dados."),
    ("pay", "Pagamentos", "Stripe e Mercado Pago: Pix, cartão, assinaturas e webhooks."),
    ("ship", "Qualidade e deploy", "Testes, Docker e CI/CD na Vercel, Render e AWS."),
]

# arquivo, etiqueta, nome, descrição, tecnologias, selo
PROJECTS = [
    ("saude-facil", "SaaS · Saúde", "Saúde Fácil",
     "Agendamento de consultas para pacientes, profissionais e clínicas, com prontuário "
     "eletrônico, telemedicina e lista de espera.",
     ["Next.js", "TypeScript", "TanStack Query", "Zustand"], "NO AR"),
    ("expertgp", "Sistema · Gestão pública", "ExpertGP",
     "Gestão para prefeituras: programas, indicadores, funcionários e contratos, com "
     "dashboards, permissões e logs de auditoria.",
     ["React", "Fastify", "Prisma", "PostgreSQL"], "NO AR"),
    ("imobcore", "Plataforma · Imobiliárias", "ImobCore",
     "Gestão de imóveis em micro-frontends e microsserviços, com Module Federation, "
     "API gateway e cobertura mínima de testes de 95%.",
     ["Next.js", "Fastify", "Docker", "Vitest"], "CÓDIGO"),
    ("codeplay", "Plataforma · Educação", "CodePlay",
     "Compartilhamento de vídeos sobre programação, com comentários, inscrições e "
     "upload na nuvem. Arquitetura baseada em DDD.",
     ["Next.js", "Fastify", "MongoDB", "AWS S3"], "CÓDIGO"),
    ("rhcontrol", "Sistema · RH", "RHControl",
     "Gestão de funcionários com cadastro, relatórios e geração de documentos em PDF, "
     "com dados sincronizados em tempo real.",
     ["React", "TypeScript", "Firebase", "Zustand"], "NO AR"),
    ("gymevolution", "Aplicação · Fitness", "GymEvolution",
     "Acompanhamento de musculação: planilhas de treino, dieta e gráficos da evolução "
     "física, com API própria e testada.",
     ["React", "Fastify", "Prisma", "PostgreSQL"], "CÓDIGO"),
]

TITLES = [
    ("about", "Sobre"),
    ("services", "O que eu faço"),
    ("projects", "Projetos em destaque"),
    ("more", "Outros projetos e estudos"),
    ("stack", "Tecnologias"),
    ("stats", "Atividade"),
    ("contact", "Contato"),
]

# Logo LL em vetor (área do desenho: x 266-814, y 256-824).
LOGO = (
    f'<path fill="{SKY}" d="M297 256h31q31 0 31 31v323q0 31 31 31h43q31 0 17 27L372 807l20-41q14-29-17-29h-78q-31 0-31-31V287q0-31 31-31z"/>'
    f'<path fill="{DEEP}" d="M680 307 560 510q-15 26-15 56v227q0 31 31 31h207q31 0 31-31v-7q0-31-31-31H666q-31 0-31-31V437q0-31 12-58z"/>'
)


def header():
    h, x = 250, 264
    css = (
        ".a{animation:a 15s ease-in-out infinite alternate}.b{animation:b 19s ease-in-out infinite alternate}"
        ".i1,.i2,.i3{animation:in .9s ease-out both}.i2{animation-delay:.2s}.i3{animation-delay:.45s}"
        ".bar{transform-box:fill-box;animation:bar 1.4s ease-out both .3s}.c{animation:c 1.1s steps(1) infinite}"
        "@keyframes a{to{transform:translate(80px,34px)}}@keyframes b{to{transform:translate(-100px,-24px)}}"
        "@keyframes in{from{opacity:0;transform:translateY(8px)}}@keyframes bar{from{transform:scaleX(0)}}"
        "@keyframes c{50%{opacity:0}}"
    )
    save("header.svg", W, h, f"{NAME}, {ROLE}. {TAGLINE}.", f"""
<defs>
<clipPath id="k"><rect width="{W}" height="{h}" rx="18"/></clipPath>
<filter id="f" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="50"/></filter>
<pattern id="p" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0v28" fill="none" stroke="{LINE}" stroke-opacity=".05"/></pattern>
</defs>
<g clip-path="url(#k)"><rect width="{W}" height="{h}" fill="{BLACK}"/><rect width="{W}" height="{h}" fill="url(#p)"/>
<g filter="url(#f)"><circle class="a" cx="640" cy="30" r="120" fill="{ROYAL}" opacity=".5"/><circle class="b" cx="840" cy="230" r="105" fill="{SKY}" opacity=".26"/></g></g>
<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="18" fill="none" stroke="{LINE}" stroke-opacity=".14"/>
<g class="i1"><g transform="translate(-6 -10) scale(.25)">{LOGO}</g></g>
<g class="i2">{text(x, 98, NAME, 46, weight=700, extra='letter-spacing="-.5"')}
{text(x + 2, 134, ROLE, 22, "url(#g)", 600)}<rect class="bar" x="{x + 2}" y="148" width="120" height="3" rx="1.5" fill="url(#g)"/></g>
<g class="i3">{text(x + 2, 181, TAGLINE, 16, SOFT)}
<text class="m" x="{x + 2}" y="209" font-size="13" fill="{FAINT}"><tspan fill="{SKY}">~</tspan> {esc(PLACE)}<tspan class="c" fill="{SKY}"> ▍</tspan></text></g>""", css)


def titles():
    for i, (key, label) in enumerate(TITLES, 1):
        x = 62 + measure(label, 22) + 24
        save(f"title-{key}.svg", W, 54, f"{i:02} / {label}",
             text(2, 35, f"{i:02} /", 15, ROYAL, mono=True) + text(62, 36, label, 22, weight=600)
             + rule(x, 28, W - x - 2, 1, .14)
             + f'<rect x="{x:g}" y="27.5" width="64" height="2" rx="1" fill="url(#g)"/>')


def about():
    body, n = paragraph(32, 80, ABOUT, 16, 510, 26)
    h, x = max(80 + n * 26 + 18, 236), 604
    items = "".join(
        f'<circle cx="{x + 9}" cy="{y}" r="9" fill="{ROYAL}" fill-opacity=".2" stroke="{SKY}" stroke-opacity=".55"/>'
        f'<path d="M{x + 5} {y}l3 3 5-6" fill="none" stroke="{SKY}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        + text(x + 30, y + 5, item, 14.5)
        for item, y in ((t, 80 + i * 36) for i, t in enumerate(HIGHLIGHTS))
    )
    save("about.svg", W, h, f"{ABOUT} {'. '.join(HIGHLIGHTS)}.",
         frame(W, h) + prompt(32, 42, "whoami") + body + rule(x - 26, 58, 1, h - 90)
         + prompt(x, 42, "como trabalho") + items)


ICONS = {
    "web": '<rect x="0" y="1" width="26" height="20" rx="3"/><path d="M0 7h26M4 4h.01M8 4h.01"/>',
    "api": '<path d="M8 4 1 11l7 7M18 4l7 7-7 7M15 1l-4 20"/>',
    "pay": '<rect x="0" y="2" width="26" height="18" rx="3"/><path d="M0 8h26M5 15h6"/>',
    "ship": '<path d="M13 21V6M6 12l7-7 7 7M2 1h22"/>',
}


def services():
    h, col, row = 224, (W - 48) / 2, 88
    body = frame(W, h) + rule(W / 2, 36, 1, h - 72, .1) + rule(40, h / 2, W - 80, 1, .1)
    for i, (icon, name, desc) in enumerate(SERVICES):
        x, y = 40 + i % 2 * col, 34 + i // 2 * row
        body += (
            f'<rect x="{x}" y="{y}" width="50" height="50" rx="12" fill="{ROYAL}" fill-opacity=".15" stroke="{ROYAL}" stroke-opacity=".5"/>'
            f'<g transform="translate({x + 12} {y + 14})" fill="none" stroke="{SKY}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
            + text(x + 68, y + 18, name, 18, weight=600)
            + paragraph(x + 68, y + 41, desc, 14.5, col - 100, 20, SOFT, 2)[0]
        )
    save("services.svg", W, h, " ".join(f"{n}: {d}" for _, n, d in SERVICES), body)


def projects():
    w, h = 434, 214
    css = ".p{animation:p 2.2s ease-in-out infinite}@keyframes p{50%{opacity:.25}}"
    for key, tag, name, desc, stack, badge in PROJECTS:
        bw = measure(badge, 10.5, True) + 34
        bx, live = w - 24 - bw, badge == "NO AR"
        pulse = ' class="p"' if live else ""
        chips, x = "", 26
        for item in stack:
            cw = measure(item, 11.5, True) + 18
            chips += (f'<rect x="{x:g}" y="170" width="{cw:g}" height="22" rx="11" fill="{CHIP}" stroke="{LINE}" stroke-opacity=".16"/>'
                      + text(x + cw / 2, 185, item, 11.5, anchor="middle", mono=True))
            x += cw + 8
        if x > w - 10:
            raise ValueError(f"Tecnologias não cabem no card {name}")
        save(f"project-{key}.svg", w, h, f"{name}: {desc} Tecnologias: {', '.join(stack)}.",
             f'<clipPath id="k"><rect width="{w}" height="{h}" rx="14"/></clipPath>' + frame(w, h)
             + f'<rect width="{w}" height="3" fill="url(#g)" clip-path="url(#k)"/>'
             + text(26, 38, tag.upper(), 11.5, SKY, mono=True)
             + f'<rect x="{bx:g}" y="22" width="{bw:g}" height="24" rx="12" fill="{ROYAL}" fill-opacity=".18" stroke="{ROYAL}" stroke-opacity=".6"/>'
             + f'<circle{pulse} cx="{bx + 13:g}" cy="34" r="3.5" fill="{SKY if live else ROYAL}"/>'
             + text(bx + 22, 38, badge, 10.5, weight=700, mono=True)
             + text(26, 74, name, 22, weight=700) + text(w - 30, 74, "↗", 18, FAINT, anchor="end")
             + paragraph(26, 100, desc, 13.5, w - 52, 20, SOFT, 3)[0] + chips, css)


def footer():
    css = ".s{animation:s 6s linear infinite}@keyframes s{from{transform:translateX(-200px)}to{transform:translateX(900px)}}"
    save("footer.svg", W, 90, "Obrigado pela visita", f"""
<defs><linearGradient id="s"><stop offset="0" stop-color="{SKY}" stop-opacity="0"/><stop offset=".5" stop-color="{SKY}"/><stop offset="1" stop-color="{SKY}" stop-opacity="0"/></linearGradient></defs>
{rule(0, 20, W, 1, .14)}<rect class="s" y="19.5" width="180" height="2" fill="url(#s)"/>
{text(W / 2, 60, "Obrigado pela visita · vamos construir algo juntos", 15, SOFT, anchor="middle")}""", css)


if __name__ == "__main__":
    for build in (header, titles, about, services, projects, footer):
        build()
