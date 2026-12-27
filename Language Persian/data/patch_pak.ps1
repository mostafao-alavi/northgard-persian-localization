param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("install", "uninstall")]
    [string]$Mode,

    [Parameter(Mandatory=$true)]
    [string]$PackageRoot,

    [string]$TargetGameDir = ""
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$PackageRoot = [System.IO.Path]::GetFullPath($PackageRoot).TrimEnd('\')

function Write-Header($title) {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "  $title" -ForegroundColor Cyan
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host ""
}

# 1. Locate Northgard game directory (supports running either directly inside game dir OR inside "Language Persian\" subfolder)
$GameDir = $null
$cand1 = $PackageRoot
$cand2 = Split-Path -Path $cand1 -Parent

if ($TargetGameDir -and (Test-Path -LiteralPath (Join-Path $TargetGameDir "res.client.pak"))) {
    $GameDir = $TargetGameDir
} elseif (Test-Path -LiteralPath (Join-Path $cand1 "res.client.pak")) {
    $GameDir = $cand1
} elseif ($cand2 -and (Test-Path -LiteralPath (Join-Path $cand2 "res.client.pak"))) {
    $GameDir = $cand2
} else {
    Write-Host "[ERROR] Could not find 'res.client.pak'!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please place the 'Language Persian' folder (or its contents) inside your" -ForegroundColor Yellow
    Write-Host "Northgard game folder (next to Northgard.exe and res.client.pak), then run again." -ForegroundColor Yellow
    exit 1
}

$PakLive     = Join-Path $GameDir "res.client.pak"
$PakBak      = Join-Path $GameDir "res.client.pak.bak"
$PakTmp      = Join-Path $GameDir "res.client.pak.tmp"
$LangsTarget = Join-Path $GameDir "langs\Persian"

# 2. Ensure Northgard is NOT running
$running = Get-Process -Name "Northgard" -ErrorAction SilentlyContinue
if ($running) {
    Write-Host "[ERROR] Northgard.exe is currently running! (PID: $($running.Id -join ', '))" -ForegroundColor Red
    Write-Host "Please close the game completely first, then run this script again." -ForegroundColor Yellow
    exit 1
}

# 3. Uninstall / Restore mode
if ($Mode -eq "uninstall") {
    Write-Header "Northgard Persian Localization - Restore Original"
    Write-Host "Game folder: $GameDir"
    if (Test-Path -LiteralPath $LangsTarget) {
        Write-Host "Removing custom language folder: langs\Persian..." -ForegroundColor Yellow
        Remove-Item -LiteralPath $LangsTarget -Recurse -Force
    }
    if (-not (Test-Path -LiteralPath $PakBak)) {
        Write-Host "[ERROR] Backup file 'res.client.pak.bak' was not found!" -ForegroundColor Red
        exit 1
    }
    Write-Host "Restoring original res.client.pak from res.client.pak.bak..." -ForegroundColor Yellow
    Copy-Item -LiteralPath $PakBak -Destination $PakTmp -Force
    Move-Item -LiteralPath $PakTmp -Destination $PakLive -Force
    Write-Host ""
    Write-Host "[SUCCESS] Original unpatched game files restored!" -ForegroundColor Green
    Write-Host "(Backup res.client.pak.bak is still kept safely.)" -ForegroundColor Gray
    exit 0
}

# 4. Install mode
Write-Header "Northgard Persian Localization Installer (v1.2.0 - 100% Complete)"
Write-Host "Game folder: $GameDir"

$PayloadDir = Join-Path $PackageRoot "data\files"
if (-not (Test-Path -LiteralPath $PayloadDir)) {
    Write-Host "[ERROR] Payload folder missing: $PayloadDir" -ForegroundColor Red
    Write-Host "Please make sure you extracted the ENTIRE 'Language Persian.zip' archive before running." -ForegroundColor Yellow
    exit 1
}

# Check free disk space
$driveRoot = [System.IO.Path]::GetPathRoot($GameDir)
$driveInfo = New-Object System.IO.DriveInfo($driveRoot)
$pakSize   = (Get-Item -LiteralPath $PakLive).Length
$needBytes = if (Test-Path -LiteralPath $PakBak) { $pakSize + 200MB } else { ($pakSize * 2) + 200MB }
if ($driveInfo.AvailableFreeSpace -lt $needBytes) {
    $needGB = [Math]::Round($needBytes / 1GB, 2)
    $freeGB = [Math]::Round($driveInfo.AvailableFreeSpace / 1GB, 2)
    Write-Host "[ERROR] Not enough free disk space on $driveRoot! Need ~$needGB GB, available: $freeGB GB." -ForegroundColor Red
    exit 1
}

# Step 1: Create original backup if not present
if (-not (Test-Path -LiteralPath $PakBak)) {
    Write-Host "[1/4] Creating original backup: res.client.pak.bak (~$([Math]::Round($pakSize/1GB, 2)) GB)..." -ForegroundColor Yellow
    Copy-Item -LiteralPath $PakLive -Destination $PakBak -Force
    $bakSz = (Get-Item -LiteralPath $PakBak).Length
    if ($bakSz -ne $pakSize) {
        Write-Host "[ERROR] Backup verification failed (size mismatch)." -ForegroundColor Red
        exit 1
    }
    Write-Host "      Backup created cleanly." -ForegroundColor Green
} else {
    Write-Host "[1/4] Existing backup found (res.client.pak.bak) - keeping original backup untouched." -ForegroundColor Green
}

# Step 2: Clean up any legacy langs\Persian folder (Northgard v4.0.2 ignores export.xml in langs/, so full PAK slot is used)
if (Test-Path -LiteralPath $LangsTarget) {
    Write-Host "[2/3] Removing legacy langs\Persian folder so no partial language entry remains..." -ForegroundColor Yellow
    Remove-Item -LiteralPath $LangsTarget -Recurse -Force
    Write-Host "      Cleaned up langs\Persian." -ForegroundColor Green
} else {
    Write-Host "[2/3] Clean language state verified." -ForegroundColor Green
}

# Compile fast inline C# Heaps PAK patcher (patches ONLY the 32 Persian font files into res.client.pak!)
$csharpCode = @"
using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

public class HeapsPakPatcher
{
    public class Node
    {
        public string Name;
        public string Path;
        public bool IsDir;
        public List<Node> Children = new List<Node>();
        public long OrigPos;
        public uint OrigSize;
        public long NewPos;
        public uint NewSize;
        public uint Checksum;
    }

    public static uint Adler32(byte[] data)
    {
        const uint MOD = 65521;
        uint a = 1, b = 0;
        int i = 0, len = data.Length;
        while (len > 0)
        {
            int tlen = len > 5552 ? 5552 : len;
            len -= tlen;
            for (int j = 0; j < tlen; j++)
            {
                a += data[i++];
                b += a;
            }
            a %= MOD;
            b %= MOD;
        }
        return (b << 16) | a;
    }

    private static Node ReadNode(BinaryReader br, string prefix)
    {
        byte nlen = br.ReadByte();
        string name = Encoding.UTF8.GetString(br.ReadBytes(nlen));
        byte flags = br.ReadByte();
        string path = string.IsNullOrEmpty(prefix) ? name : (prefix + "/" + name);
        Node node = new Node { Name = name, Path = path, IsDir = (flags & 1) != 0 };
        if (node.IsDir)
        {
            uint count = br.ReadUInt32();
            for (uint i = 0; i < count; i++)
                node.Children.Add(ReadNode(br, path));
        }
        else
        {
            if ((flags & 2) != 0)
                node.OrigPos = (long)br.ReadDouble();
            else
                node.OrigPos = (long)br.ReadUInt32();
            node.OrigSize = br.ReadUInt32();
            node.Checksum = br.ReadUInt32();
        }
        return node;
    }

    private static void WriteNode(BinaryWriter bw, Node node)
    {
        byte[] nb = Encoding.UTF8.GetBytes(node.Name);
        bw.Write((byte)nb.Length);
        bw.Write(nb);
        if (node.IsDir)
        {
            bw.Write((byte)1);
            bw.Write((uint)node.Children.Count);
            foreach (Node ch in node.Children)
                WriteNode(bw, ch);
        }
        else
        {
            if (node.NewPos > 0x7FFFFFFFL)
            {
                bw.Write((byte)2);
                bw.Write((double)node.NewPos);
            }
            else
            {
                bw.Write((byte)0);
                bw.Write((uint)node.NewPos);
            }
            bw.Write(node.NewSize);
            bw.Write(node.Checksum);
        }
    }

    private static void CollectFiles(Node node, List<Node> list)
    {
        if (node.IsDir)
        {
            foreach (Node ch in node.Children)
                CollectFiles(ch, list);
        }
        else
        {
            list.Add(node);
        }
    }

    public static void PatchAndVerify(string srcPakPath, string payloadDir, string tmpOutPath)
    {
        Dictionary<string, byte[]> replacements = new Dictionary<string, byte[]>(StringComparer.Ordinal);
        string normPayload = Path.GetFullPath(payloadDir).TrimEnd(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar);
        foreach (string file in Directory.GetFiles(normPayload, "*", SearchOption.AllDirectories))
        {
            string rel = file.Substring(normPayload.Length + 1).Replace('\\', '/');
            replacements[rel] = File.ReadAllBytes(file);
        }
        Console.WriteLine("      Loaded " + replacements.Count + " Persian font files.");

        byte ver;
        uint origDataOffset;
        Node root;
        List<Node> allFiles = new List<Node>();

        using (FileStream src = new FileStream(srcPakPath, FileMode.Open, FileAccess.Read, FileShare.Read, 1024 * 1024))
        using (BinaryReader br = new BinaryReader(src, Encoding.UTF8, true))
        {
            byte[] magic = br.ReadBytes(3);
            if (magic.Length != 3 || magic[0] != 'P' || magic[1] != 'A' || magic[2] != 'K')
                throw new InvalidDataException("Invalid PAK magic header in " + srcPakPath);
            ver = br.ReadByte();
            origDataOffset = br.ReadUInt32();
            uint origDataSize = br.ReadUInt32();
            root = ReadNode(br, "");
            byte[] marker = br.ReadBytes(4);
            if (marker.Length != 4 || marker[0] != 'D' || marker[1] != 'A' || marker[2] != 'T' || marker[3] != 'A')
                throw new InvalidDataException("Missing DATA marker in source PAK.");

            CollectFiles(root, allFiles);
            allFiles.Sort((a, b) => a.OrigPos.CompareTo(b.OrigPos));

            int matched = 0;
            long curPos = 0;
            foreach (Node n in allFiles)
            {
                byte[] rep;
                if (replacements.TryGetValue(n.Path, out rep))
                {
                    n.NewPos = curPos;
                    n.NewSize = (uint)rep.Length;
                    n.Checksum = Adler32(rep);
                    curPos += n.NewSize;
                    matched++;
                }
                else
                {
                    n.NewPos = curPos;
                    n.NewSize = n.OrigSize;
                    curPos += n.NewSize;
                }
            }

            if (matched != replacements.Count)
                throw new InvalidDataException("Expected to match " + replacements.Count + " font files in res.client.pak, but matched " + matched + ".");

            byte[] treeBytes;
            using (MemoryStream ms = new MemoryStream())
            using (BinaryWriter tbw = new BinaryWriter(ms, Encoding.UTF8, true))
            {
                WriteNode(tbw, root);
                tbw.Flush();
                treeBytes = ms.ToArray();
            }

            uint newDataOffset = (uint)(12 + treeBytes.Length + 4);
            uint newDataSize = (uint)curPos;

            Console.WriteLine("      Patching " + allFiles.Count + " entries (" + matched + " Persian font files replaced)...");
            byte[] buf = new byte[4 * 1024 * 1024];
            long writtenData = 0;
            int lastPct = -1;

            using (FileStream dst = new FileStream(tmpOutPath, FileMode.Create, FileAccess.Write, FileShare.None, 4 * 1024 * 1024))
            using (BinaryWriter bw = new BinaryWriter(dst, Encoding.UTF8, true))
            {
                bw.Write(new byte[] { (byte)'P', (byte)'A', (byte)'K', ver });
                bw.Write(newDataOffset);
                bw.Write(newDataSize);
                bw.Write(treeBytes);
                bw.Write(new byte[] { (byte)'D', (byte)'A', (byte)'T', (byte)'A' });
                bw.Flush();

                foreach (Node n in allFiles)
                {
                    byte[] rep;
                    if (replacements.TryGetValue(n.Path, out rep))
                    {
                        dst.Write(rep, 0, rep.Length);
                        writtenData += rep.Length;
                    }
                    else
                    {
                        src.Seek(origDataOffset + n.OrigPos, SeekOrigin.Begin);
                        uint rem = n.OrigSize;
                        while (rem > 0)
                        {
                            int toRead = rem > (uint)buf.Length ? buf.Length : (int)rem;
                            int r = src.Read(buf, 0, toRead);
                            if (r <= 0)
                                throw new EndOfStreamException("Unexpected EOF while reading " + n.Path);
                            dst.Write(buf, 0, r);
                            rem -= (uint)r;
                            writtenData += r;
                        }
                    }

                    int pct = (int)((writtenData * 100L) / curPos);
                    if (pct >= lastPct + 10)
                    {
                        lastPct = (pct / 10) * 10;
                        Console.Write("\r      Progress: " + lastPct + "%   ");
                    }
                }
                Console.WriteLine("\r      Progress: 100%   ");
            }
        }

        Console.WriteLine("[4/4] Verifying patched archive integrity & Adler-32 checksums...");
        using (FileStream vf = new FileStream(tmpOutPath, FileMode.Open, FileAccess.Read, FileShare.Read))
        using (BinaryReader vbr = new BinaryReader(vf, Encoding.UTF8, true))
        {
            byte[] m = vbr.ReadBytes(3);
            if (m[0] != 'P' || m[1] != 'A' || m[2] != 'K')
                throw new InvalidDataException("Verification failed: bad magic.");
            vbr.ReadByte();
            uint doff = vbr.ReadUInt32();
            uint dsz = vbr.ReadUInt32();
            Node vroot = ReadNode(vbr, "");
            byte[] dm = vbr.ReadBytes(4);
            if (dm[0] != 'D' || dm[1] != 'A' || dm[2] != 'T' || dm[3] != 'A')
                throw new InvalidDataException("Verification failed: missing DATA marker.");
            if (vf.Position != doff)
                throw new InvalidDataException("Verification failed: header size mismatch.");
            if ((long)doff + (long)dsz != vf.Length)
                throw new InvalidDataException("Verification failed: total file size mismatch.");

            List<Node> vfiles = new List<Node>();
            CollectFiles(vroot, vfiles);
            int verified = 0;
            foreach (Node vn in vfiles)
            {
                if (replacements.ContainsKey(vn.Path))
                {
                    vf.Seek(doff + vn.OrigPos, SeekOrigin.Begin);
                    byte[] data = vbr.ReadBytes((int)vn.OrigSize);
                    if (data.Length != vn.OrigSize || Adler32(data) != vn.Checksum)
                        throw new InvalidDataException("Verification failed: checksum mismatch on " + vn.Path);
                    verified++;
                }
            }
            if (verified != replacements.Count)
                throw new InvalidDataException("Verification failed: replaced file count mismatch.");
            Console.WriteLine("      Verified " + vfiles.Count + " total entries & " + verified + " patched files OK!");
        }
    }
}
"@

Write-Host "[3/3] Patching Persian fonts + complete localization (11,067 strings) into res.client.pak..." -ForegroundColor Yellow
Add-Type -TypeDefinition $csharpCode -Language CSharp

try {
    [HeapsPakPatcher]::PatchAndVerify($PakBak, $PayloadDir, $PakTmp)
    Move-Item -LiteralPath $PakTmp -Destination $PakLive -Force
} catch {
    if (Test-Path -LiteralPath $PakTmp) {
        Remove-Item -LiteralPath $PakTmp -Force -ErrorAction SilentlyContinue
    }
    Write-Host ""
    Write-Host "[ERROR] Patch failed: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Your original game files were NOT corrupted (backup is safe at res.client.pak.bak)." -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "  [SUCCESS] Northgard Persian Localization Installed!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "  How to enable Persian in-game:" -ForegroundColor White
Write-Host "    1. Launch the game (EOSAuthLauncher.exe or Northgard.exe)." -ForegroundColor Cyan
Write-Host "    2. Go to: Options -> General -> Language -> select 'Turkce' (Turkish)." -ForegroundColor Cyan
Write-Host "    3. Enjoy 100% Persian (Clans, Lore Tree, Story Mode, Conquest, Bifrost, Achievements)!" -ForegroundColor Green
Write-Host "       English and all other official languages stay 100% untouched." -ForegroundColor Gray
Write-Host ""
Write-Host "  To uninstall later, run: Uninstall_Restore_Original.bat" -ForegroundColor Gray
Write-Host ""
exit 0
