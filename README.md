# MergeTXT 📝

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful Python script that merges all `.cs` files from a directory and its subdirectories into a single `.txt` file. Perfect for Unity projects, code reviews, or creating AI training datasets.

**[🇹🇷 Türkçe](#türkçe) | [🇬🇧 English](#english)**

---

## English

### 📋 Features

- **Recursive Scanning**: Automatically scans all subdirectories
- **Smart Filtering**: Exclude specific directories (Unity folders by default)
- **Multiple Encodings**: Supports UTF-8, UTF-8-BOM, CP1254, and Latin-1
- **Flexible Sorting**: Sort by path, filename, or modification time
- **Size Limiting**: Skip files exceeding a maximum size
- **Line Ending Control**: Choose between LF or CRLF
- **Dry Run Mode**: Preview which files will be processed
- **Symlink Support**: Optional symbolic link following

### 🚀 Installation

No installation required! Just download the script:

```bash
git clone https://github.com/yourusername/MergeTXT.git
cd MergeTXT
```

**Requirements**: Python 3.10 or higher

### 💻 Usage

#### Basic Usage

```bash
python merge_cs.py
```

This will:
- Scan the current directory
- Find all `.cs` files
- Create `merged_cs.txt` in the same directory

#### Advanced Usage

```bash
# Scan a specific directory
python merge_cs.py --root /path/to/unity/project

# Custom output file
python merge_cs.py --out output/all_scripts.txt

# Exclude additional directories
python merge_cs.py --exclude-dirs "Library,Logs,Temp,MyCustomFolder"

# Sort by modification time
python merge_cs.py --sort mtime

# Use Windows line endings (CRLF)
python merge_cs.py --newline crlf

# Skip files larger than 500KB
python merge_cs.py --max-file-size 512000

# Preview without creating output
python merge_cs.py --dry-run

# Follow symbolic links
python merge_cs.py --follow-symlinks
```

### 📖 Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--root` | Root directory to scan | Script's directory |
| `--out` | Output file path | `merged_cs.txt` |
| `--exclude-dirs` | Comma-separated directories to exclude | Unity folders* |
| `--newline` | Line ending format (`lf` or `crlf`) | `lf` |
| `--sort` | Sort criterion (`path`, `name`, `mtime`) | `path` |
| `--max-file-size` | Maximum file size in bytes | None |
| `--follow-symlinks` | Follow symbolic links | `false` |
| `--dry-run` | Preview without writing | `false` |

*Default excluded directories: `Library`, `Logs`, `Temp`, `Obj`, `.git`, `.vs`, `Build`, `Bin`, `UserSettings`

### 📂 Output Format

```
===== PlayerController.cs =====
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    // ... code ...
}

===== GameManager.cs =====
using UnityEngine;

public class GameManager : MonoBehaviour
{
    // ... code ...
}
```

### 🎯 Use Cases

- **Code Reviews**: Consolidate all scripts for easy review
- **AI Training**: Prepare datasets for machine learning models
- **Documentation**: Create comprehensive code documentation
- **Backup**: Quick snapshot of all C# scripts
- **Analysis**: Feed into code analysis tools

### 🛠️ Examples

#### Unity Project Analysis

```bash
python merge_cs.py --root "C:/Projects/MyGame" --out "analysis/scripts.txt" --sort mtime
```

#### Large Codebase with Filters

```bash
python merge_cs.py --root /home/user/project --exclude-dirs "Library,Logs,Tests,ThirdParty" --max-file-size 1000000
```

#### Cross-Platform Compatible Output

```bash
python merge_cs.py --newline crlf --sort name --out merged_windows.txt
```

### 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

### 🐛 Bug Reports

Found a bug? Please open an issue with:
- Your Python version
- Operating system
- Command used
- Error message

---

## Türkçe

### 📋 Özellikler

- **Özyinelemeli Tarama**: Tüm alt klasörleri otomatik tarar
- **Akıllı Filtreleme**: Belirli klasörleri hariç tut (varsayılan: Unity klasörleri)
- **Çoklu Kodlama**: UTF-8, UTF-8-BOM, CP1254 ve Latin-1 destekler
- **Esnek Sıralama**: Yola, dosya adına veya değiştirilme zamanına göre sırala
- **Boyut Sınırlama**: Maksimum boyutu aşan dosyaları atla
- **Satır Sonu Kontrolü**: LF veya CRLF seç
- **Kuru Çalıştırma Modu**: Hangi dosyaların işleneceğini önizle
- **Sembolik Link Desteği**: İsteğe bağlı sembolik link takibi

### 🚀 Kurulum

Kurulum gerektirmez! Sadece scripti indirin:

```bash
git clone https://github.com/yourusername/MergeTXT.git
cd MergeTXT
```

**Gereksinimler**: Python 3.10 veya üzeri

### 💻 Kullanım

#### Temel Kullanım

```bash
python merge_cs.py
```

Bu komut:
- Mevcut dizini tarar
- Tüm `.cs` dosyalarını bulur
- Aynı dizinde `merged_cs.txt` oluşturur

#### İleri Seviye Kullanım

```bash
# Belirli bir dizini tara
python merge_cs.py --root /unity/projem/yolu

# Özel çıktı dosyası
python merge_cs.py --out cikti/tum_scriptler.txt

# Ek klasörleri hariç tut
python merge_cs.py --exclude-dirs "Library,Logs,Temp,OzelKlasor"

# Değiştirilme zamanına göre sırala
python merge_cs.py --sort mtime

# Windows satır sonları kullan (CRLF)
python merge_cs.py --newline crlf

# 500KB'dan büyük dosyaları atla
python merge_cs.py --max-file-size 512000

# Çıktı oluşturmadan önizle
python merge_cs.py --dry-run

# Sembolik linkleri takip et
python merge_cs.py --follow-symlinks
```

### 📖 Komut Satırı Seçenekleri

| Seçenek | Açıklama | Varsayılan |
|---------|----------|------------|
| `--root` | Taranacak kök dizin | Script'in bulunduğu dizin |
| `--out` | Çıktı dosyası yolu | `merged_cs.txt` |
| `--exclude-dirs` | Virgülle ayrılmış hariç tutulacak dizinler | Unity klasörleri* |
| `--newline` | Satır sonu formatı (`lf` veya `crlf`) | `lf` |
| `--sort` | Sıralama kriteri (`path`, `name`, `mtime`) | `path` |
| `--max-file-size` | Maksimum dosya boyutu (byte) | Yok |
| `--follow-symlinks` | Sembolik linkleri takip et | `false` |
| `--dry-run` | Yazmadan önizle | `false` |

*Varsayılan hariç tutulan dizinler: `Library`, `Logs`, `Temp`, `Obj`, `.git`, `.vs`, `Build`, `Bin`, `UserSettings`

### 📂 Çıktı Formatı

```
===== PlayerController.cs =====
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    // ... kod ...
}

===== GameManager.cs =====
using UnityEngine;

public class GameManager : MonoBehaviour
{
    // ... kod ...
}
```

### 🎯 Kullanım Alanları

- **Kod İncelemeleri**: Tüm scriptleri kolay inceleme için birleştir
- **Yapay Zeka Eğitimi**: Makine öğrenimi modelleri için veri setleri hazırla
- **Dokümantasyon**: Kapsamlı kod dokümantasyonu oluştur
- **Yedekleme**: Tüm C# scriptlerinin hızlı anlık görüntüsü
- **Analiz**: Kod analiz araçlarına besle

### 🛠️ Örnekler

#### Unity Proje Analizi

```bash
python merge_cs.py --root "C:/Projeler/Oyunum" --out "analiz/scriptler.txt" --sort mtime
```

#### Filtreli Büyük Kod Tabanı

```bash
python merge_cs.py --root /home/kullanici/proje --exclude-dirs "Library,Logs,Tests,ThirdParty" --max-file-size 1000000
```

#### Platformlar Arası Uyumlu Çıktı

```bash
python merge_cs.py --newline crlf --sort name --out merged_windows.txt
```

### 🤝 Katkıda Bulunma

Katkılarınız hoş karşılanır! Şunları yapabilirsiniz:

1. Depoyu fork edin
2. Özellik dalı oluşturun (`git checkout -b feature/HarikaOzellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Harika özellik eklendi'`)
4. Dalınızı push edin (`git push origin feature/HarikaOzellik`)
5. Pull Request açın

### 📄 Lisans

Bu proje MIT Lisansı altında lisanslanmıştır - detaylar için LICENSE dosyasına bakın.

### 🐛 Hata Raporları

Bir hata mı buldunuz? Lütfen şunları içeren bir issue açın:
- Python sürümünüz
- İşletim sistemi
- Kullanılan komut
- Hata mesajı