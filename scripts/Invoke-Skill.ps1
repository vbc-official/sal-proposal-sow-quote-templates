<#
.SYNOPSIS
PowerShell runner for standalone skill repository sal-proposal-sow-quote-templates.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sal-proposal-sow-quote-templates'
)

$ErrorActionPreference = 'Stop'
$SkillId = '358'
$SkillSlug = 'sal-proposal-sow-quote-templates'
$RepoUrl = 'https://github.com/vbc-official/sal-proposal-sow-quote-templates.git'

$RequiredInputs = @(
    @{ Field = 'Approved Commercial Quote'; Detail = 'SKU list, quantities, unit pricing, term length, billing frequency, and payment terms.' },
    @{ Field = 'Discovery & ROI Summary'; Detail = 'Buyer-stated objectives, success metrics, and target go-live date.' },
    @{ Field = 'Implementation Scope'; Detail = 'Deliverables, customer responsibilities, timeline milestones, and exclusions.' },
    @{ Field = 'Legal & Billing Templates'; Detail = 'Standard MSA link or paper, tax/entity details, and renewal/uplift clauses.' }
)
$Checklist = @(
    'Executive proposal template with buyer problem, solution, and ROI summary.',
    'Standardized Order Form with clear SKUs, billing terms, and renewal clauses.',
    'Bounded SOW template with deliverables, customer duties, and out-of-scope exclusions.',
    'Pre-send commercial and legal preflight checklist.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Clear B2B Proposals, Statements of Work (SOW), and Order Forms'
            Category = 'Sales, CRM & Customer Success'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
