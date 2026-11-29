$ErrorActionPreference = 'Stop'
$out = $PSScriptRoot
$utf8 = [Text.UTF8Encoding]::new($false)
$rawPath = 'D:\RST research\uXVuhLJQpLg_transcript_raw.txt'
$raw = [IO.File]::ReadAllText($rawPath)
$text = $raw.TrimEnd([char[]]"`r`n")
Copy-Item -LiteralPath $rawPath -Destination (Join-Path $out 'uXVuhLJQpLg_transcript_raw.txt')
[xml]$q = [IO.File]::ReadAllText('D:\RST research\Nuclear_Sustainability_Codebook_v01.qdc')
$codes = @{}
foreach ($c in $q.SelectNodes('//*[local-name()="Code"]')) {
    if ($c.ParentNode.LocalName -eq 'Code') { $codes[($c.ParentNode.name + '\' + $c.name)] = [string]$c.guid }
}
$water = '01 Sustainability dimensions\Water and resource use'
$stats = '02 Evidence and knowledge\Statistics and quantitative comparisons'
$rational = '03 Legitimation strategies\Rationalization'
$s1 = 'Nuclear fuel could power the world for billions of years.'
$s2 = 'But proof reserves of uranium only say about 90.'
$s3 = $text.Substring($text.IndexOf('Well, that number'))
if (($s1 + ' ' + $s2 + ' ' + $s3) -cne $text) { throw 'Transcript mismatch' }
$segments = @(
    [pscustomobject]@{id='S01';quote=$s1;codes=@($water,$stats);rationale='Fuel availability is the topic; billions of years is the numerical longevity claim. Quantitative coding added consistently to the opening claim.'},
    [pscustomobject]@{id='S02';quote=$s2;codes=@($water,$stats);rationale='Uranium reserves are contrasted with the opening longevity estimate using about 90. Units are not added to the quote; proof reserves is retained for audio review.'},
    [pscustomobject]@{id='S03';quote=$s3;codes=@($water,$stats,$rational);rationale='The linked explanation extends fuel availability through technologies and resource assumptions. Numerical steps and the breeder mechanism warrant the longevity argument. Keep both sentences together to preserve the referent of Then it.'}
)
$name = 'uXVuhLJQpLg_Fuel_longevity_AI_PROPOSED'
$header = @(
    'RESEARCH RECORD: AI-proposed coding; pending researcher review.',
    'Video ID: uXVuhLJQpLg | Source: https://www.youtube.com/watch?v=uXVuhLJQpLg',
    'Audio, publication date, speaker credentials, discipline and eligibility: unverified.',
    'TRANSCRIPT (user supplied; wording preserved; timestamps unavailable):'
) -join "`n"
$coded = ($segments | ForEach-Object { '#CODE' + ($_.codes -join '&&') + "`n" + $_.quote + "`n#ENDCODE" }) -join "`n"
$preprocessor = '#TEXT' + $name + "`n" + $header + "`n" + $coded + "`n"
[IO.File]::WriteAllText((Join-Path $out 'uXVuhLJQpLg_proposed_preprocessor.txt'),$preprocessor,$utf8)
$rtf = '{\rtf1\ansi\deff0{\fonttbl{\f0 Arial;}}\f0\fs22 ' + $preprocessor.Replace('\','\\').Replace('{','\{').Replace('}','\}').Replace("`n","\par`r`n") + '}'
[IO.File]::WriteAllText((Join-Path $out 'uXVuhLJQpLg_proposed_preprocessor.rtf'),$rtf,[Text.Encoding]::ASCII)
$rows = foreach ($seg in $segments) {
    $start = $text.IndexOf($seg.quote,[StringComparison]::Ordinal)
    foreach ($code in $seg.codes) {
        if (-not $codes.ContainsKey($code)) { throw "Unknown code $code" }
        [pscustomobject]@{segment_id=$seg.id;video_id='uXVuhLJQpLg';start_utf16_0=$start;end_utf16_exclusive=$start+$seg.quote.Length;exact_quote=$seg.quote;code_path=$code;original_qdc_guid=$codes[$code];status='AI_PROPOSED_PENDING_RESEARCHER_REVIEW';rationale=$seg.rationale;reviewer_decision='';reviewer='';review_date='';revision_note=''}
    }
}
$rows | Export-Csv -LiteralPath (Join-Path $out 'proposed_coding.csv') -NoTypeInformation -Encoding UTF8
$rows | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $out 'proposed_coding.json') -Encoding UTF8
# Validate the delivered syntax by parsing it independently of the segment construction.
$readback = [IO.File]::ReadAllText((Join-Path $out 'uXVuhLJQpLg_proposed_preprocessor.txt'))
$matches = [regex]::Matches($readback,'(?m)^#CODE([^\r\n]+)\n([^\r\n]+)\n#ENDCODE(?:\n|$)')
if ($matches.Count -ne 3) { throw 'Wrong number of coding spans' }
$count = 0
foreach ($match in $matches) {
    foreach ($code in ($match.Groups[1].Value -split '&&')) { if (-not $codes.ContainsKey($code)) { throw 'Bad code path' }; $count++ }
}
$decoded = ($matches | ForEach-Object { $_.Groups[2].Value }) -join ' '
if ($decoded -cne $text) { throw 'Decoded source mismatch' }
foreach ($row in $rows) { if ($text.Substring($row.start_utf16_0,$row.end_utf16_exclusive-$row.start_utf16_0) -cne $row.exact_quote) { throw 'Bad offsets' } }
if ($count -ne 7 -or $name.Length -gt 63 -or $readback -match '[^\x00-\x7F]') { throw 'Count/name/encoding check failed' }
[pscustomobject]@{syntax_check='PASS';exact_transcript_check='PASS';code_path_check='PASS';offset_check='PASS';raw_copy_sha256=(Get-FileHash -LiteralPath (Join-Path $out 'uXVuhLJQpLg_transcript_raw.txt')).Hash;transcript_characters=$text.Length;spans=$matches.Count;code_assignments=$count;expected_counts=@{'Water and resource use'=3;'Statistics and quantitative comparisons'=3;'Rationalization'=1};application_import='Not asserted by this script; see validation report';offset_convention='Zero-based UTF-16, end exclusive, in raw transcript with only final line break removed. Not MAXQDA paragraph offsets.'} | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $out 'validation_static.json') -Encoding UTF8
Write-Output "PASS: 3 spans, 7 assignments, exact transcript and existing code paths."
