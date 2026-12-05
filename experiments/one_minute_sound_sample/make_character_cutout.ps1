$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$sourcePath = Join-Path $projectRoot '01_CHARACTER_BIBLE\Character_References\Adhiraiyan_Reference_v5_Character_Sheet.png'
$targetPath = Join-Path $PSScriptRoot 'Adhiraiyan_v5_front_cutout_test.png'
$source = [System.Drawing.Bitmap]::FromFile($sourcePath)
try {
    # Crop the canonical front-facing full-body pose; remove only the warm sheet background.
    $crop = New-Object System.Drawing.Rectangle(37, 23, 263, 982)
    $cutout = $source.Clone($crop, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    try {
        for ($y = 0; $y -lt $cutout.Height; $y++) {
            for ($x = 0; $x -lt $cutout.Width; $x++) {
                $pixel = $cutout.GetPixel($x, $y)
                $warmBackground = $pixel.R -gt 240 -and $pixel.G -gt 215 -and $pixel.B -gt 205 -and
                    ($pixel.R - $pixel.G) -lt 32 -and ($pixel.G - $pixel.B) -lt 28
                if ($warmBackground) {
                    $cutout.SetPixel($x, $y, [System.Drawing.Color]::FromArgb(0, $pixel.R, $pixel.G, $pixel.B))
                }
            }
        }
        $cutout.Save($targetPath, [System.Drawing.Imaging.ImageFormat]::Png)
    }
    finally {
        $cutout.Dispose()
    }
}
finally {
    $source.Dispose()
}

Write-Output "Wrote test-only cutout: $targetPath"
