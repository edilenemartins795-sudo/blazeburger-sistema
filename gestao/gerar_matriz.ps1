$ErrorActionPreference = 'Stop'
$skillsDir = 'C:\Users\kaikn\Desktop\meu-projeto\.claude\skills'
$outCsv = 'C:\Users\kaikn\Desktop\meu-projeto\gestao\matriz_skills.csv'

$mkt = @('ad-creative','ads','ai-seo','aso','brand-guidelines','brand-voice-enforcement','campaign-planner','competitor-profiling','competitors','content-strategy','copy-editing','copywriting','cro','directory-submissions','free-tools','image','influencer-marketing','launch','lead-magnets','link-building','marketing-council','marketing-ideas','marketing-loops','marketing-plan','marketing-psychology','offers','popups','pricing','product-marketing','programmatic-seo','public-relations','referrals','reverse-engineer-marketing','schema','seo-audit','seo-content-optimizer','site-architecture','social','social-media-strategy','twitter-algorithm-optimizer','video','create-an-asset','discover-brand','guideline-generation','content-research-writer','canvas-design','theme-factory','competitive-ads-extractor','search-strategy')
$tec = @('frontend-design','interactive-dashboard-builder','mcp-builder','postgres','prd-writer','skill-creator','software-architecture','system-design','tech-debt','test-driven-development','testing-strategy','webapp-testing','code-review','changelog-generator','doc-coauthoring','documentation','feature-spec','langsmith-fetch','sprint-planning')
$fin = @('3-statements','business-case-builder','check-model','comps-analysis','csv-data-summarizer','data-validation','dcf-model','financial-plan','invoice-organizer','lbo-model','merger-model','model-update','returns-analysis','unit-economics','tax-loss-harvesting','statistical-analysis')
$com = @('ab-testing','analytics','attribution','conversion-tracking','emails','email-marketing','events','onboarding','paywalls','signup','prospecting','sales-enablement','revops','account-research','buyer-list','call-prep','compose-outreach','draft-outreach','enrich-lead','funnel','lead-research-assistant','prospect-apollo','sequence-load')
$ops = @('inventory-forecasting','sop-builder','process-optimization','resource-planning','task-management','supplier-scorecard','vendor-evaluation','vendor-management','source-management','change-management','kaizen','file-organizer','knowledge-management','knowledge-synthesis','memory-management')
$cx  = @('churn-analysis','churn-prevention','cold-email','community-marketing','customer-research','canned-responses','escalation','internal-comms','response-drafting','sms','slack-messaging','user-research-synthesizer','onboarding-planner','onboarding-playbook')
$intel = @('competitive-analysis','competitive-intelligence','daily-briefing','data-context-extractor','data-exploration','data-visualization','datapack-builder','deep-research','executive-communication','kpi-dashboard','market-research','meeting-briefing','meeting-insights-analyzer','morning-note','project-status-report','qbr-builder','roadmap-builder','sector-overview','sql-queries','strategic-planning','weekly-prep-brief','client-report','client-review')
$nao = @('board-meeting-prep','catalyst-calendar','cim-builder','compensation-benchmarking','compliance','compliance-tracking','contract-negotiation','contract-review','dd-checklist','dd-meeting-prep','deal-screening','deal-sourcing','deal-tracker','dei-strategy','developer-growth-analysis','earnings-analysis','earnings-preview','employee-engagement-survey','employee-handbook-builder','ic-memo','incident-postmortem','incident-response','initiating-coverage','interview-kit-builder','investment-proposal','job-description-writer','legal-risk-assessment','ma-due-diligence','nda-triage','performance-review-assistant','pitch-deck','portfolio-monitoring','portfolio-rebalance','process-letter','resume-generator','risk-assessment','rfp-builder','spglobal-earnings-preview','spglobal-funding-digest','spglobal-tear-sheet','strip-profile','supplier-scorecard','teaser','thesis-tracker','ticket-triage','value-creation-plan','account-research-common-room','call-prep-common-room','prospect-common-room','docx','pdf','pptx','xlsx','brainstorming','idea-generation','domain-name-brainstormer','value-creation-plan')

function Dept($n){
  if ($mkt -contains $n) { return @('1 - Marketing e Branding','Alta') }
  if ($tec -contains $n) { return @('2 - Tecnologia e Desenvolvimento','Alta') }
  if ($fin -contains $n) { return @('3 - Financeiro','Alta') }
  if ($com -contains $n) { return @('4 - Comercial e Vendas','Alta') }
  if ($ops -contains $n) { return @('5/6 - Compras, Estoque, Operacoes e Logistica','Media') }
  if ($cx -contains $n)  { return @('7 - Atendimento e Sucesso do Cliente','Media') }
  if ($intel -contains $n) { return @('8 - Inteligencia Empresarial e Dados','Alta') }
  if ($nao -contains $n) { return @('Transversal / Nao prioritario para hamburgueria','Baixa') }
  return @('Transversal','Media')
}

$rows = Get-ChildItem $skillsDir -Directory | Sort-Object Name | ForEach-Object {
  $md = Join-Path $_.FullName 'SKILL.md'
  $desc = ''
  if (Test-Path $md) {
    $head = Get-Content $md -TotalCount 30
    $line = $head | Where-Object { $_ -match '^description:' } | Select-Object -First 1
    if ($line) { $desc = ($line -replace '^description:\s*','').Trim().Trim('"') }
    if (-not $desc) { $desc = ($head | Where-Object { $_.Trim() -and $_ -notmatch '^(---|name:|#)' } | Select-Object -First 1) }
  }
  $d = Dept $_.Name
  [PSCustomObject]@{
    Skill = $_.Name
    Departamento = $d[0]
    Prioridade_Blaze = $d[1]
    Descricao_resumo = ($desc -replace '"','' -replace "`n",' ' -replace "`r",' ')
    Tem_SKILL_md = (Test-Path $md)
    Ferramentas_necessarias = 'Leitura do SKILL.md; APIs/credenciais somente quando a skill indicar e houver autorizacao'
    Limitacao = 'Skill instalada nao significa integracao conectada; validar dependencia antes de usar'
  }
}
$rows | Export-Csv -Path $outCsv -NoTypeInformation -Encoding UTF8
Write-Host "Linhas: $($rows.Count)"
$rows | Group-Object Departamento | ForEach-Object { Write-Host "$($_.Name) = $($_.Count)" }
