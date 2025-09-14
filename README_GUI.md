# DWipe GUI - Minimalistic Interface

A clean, user-friendly GUI interface for the DWipe secure data wiping tool.

## Features

### 🖥️ **Drive Selection**
- Automatic detection of all physical drives
- Detailed drive information (device, name, size, free space, mount point, filesystem)
- Real-time drive list refresh
- Clear visual selection interface

### 🗑️ **Free Space Wiping**
- Secure overwriting of free disk space
- Multiple wiping patterns (random, zeros, ones, custom patterns)
- Configurable number of passes (1-10)
- Adjustable block sizes (512KB - 8MB)
- Optional verification after wiping
- Real-time progress tracking

### 💾 **Full Disk Formatting**
- Complete disk formatting with secure overwrite
- Multiple filesystem support:
  - **Cross-platform**: exFAT, FAT32, NTFS
  - **macOS**: APFS, HFS+
  - **Linux**: ext4, ext3, ext2
- Custom volume labels
- Multi-step secure erase process

### 🔒 **Advanced Security Features**
- **HPA/DCO Removal**: Eliminates Hidden Protected Areas and Device Configuration Overlay
- **SMART Data Clearing**: Removes drive usage history and logs
- **Enhanced Secure Erase**: Hardware-level secure erase when supported
- **DoD Compliance**: Department of Defense standard wiping methods

### ⚙️ **Settings & Configuration**
- Intuitive tabbed interface
- Customizable wiping parameters
- Advanced security options
- Real-time operation logging
- Progress monitoring with ETA

## Usage

### Quick Start
1. **Launch the GUI**:
   ```bash
   ./launch_gui.sh
   ```
   or
   ```bash
   python3 dwipe_gui.py
   ```

2. **Select a Drive**:
   - Click "🔄 Refresh Drives" to scan for available drives
   - Select a drive from the list to see detailed information

3. **Choose Operation**:
   - **🗑️ Wipe Free Space**: Securely overwrites only free space (non-destructive to existing files)
   - **💾 Format Disk**: Complete disk format with secure overwrite (⚠️ DESTROYS ALL DATA)

### Interface Overview

#### **Drive Selection Tab**
- Main interface for selecting drives and starting operations
- Real-time drive information display
- Operation buttons with safety confirmations
- Progress tracking with status updates

#### **Settings Tab**
- **Wiping Settings**: Configure passes, patterns, block size, verification
- **Format Settings**: Choose filesystem type and volume label

#### **Advanced Security Tab**
- Enable/disable advanced security features
- Detailed information about security operations
- Platform-specific options

#### **Log Tab**
- Real-time operation logging
- Timestamped messages
- Error reporting and status updates

## Safety Features

### 🛡️ **Multiple Confirmations**
- Clear warnings before destructive operations
- Detailed operation summaries
- Multiple confirmation dialogs for disk formatting

### 🔍 **Operation Transparency**
- Real-time logging of all operations
- Clear progress indicators
- Detailed error reporting

### ⏹️ **Safe Interruption**
- Graceful operation stopping
- Temporary file cleanup
- Safe signal handling

## Technical Details

### **Supported Platforms**
- **Linux**: Full feature support
- **macOS**: Full feature support with platform-specific optimizations
- **Windows**: Basic support (format operations may require additional tools)

### **Requirements**
- Python 3.6+
- tkinter (usually included with Python)
- Administrative privileges for disk operations
- Platform-specific tools for advanced features

### **Security Standards**
- DoD 5220.22-M compliant wiping
- Multiple overwrite passes with different patterns
- Hardware-level secure erase when available
- Hidden area detection and removal

## Important Notes

⚠️ **DESTRUCTIVE OPERATIONS**: Disk formatting permanently destroys all data. Always backup important files before proceeding.

🔐 **ADMINISTRATIVE PRIVILEGES**: Many operations require root/administrator access for direct disk manipulation.

🖥️ **PLATFORM DIFFERENCES**: Some advanced features may not be available on all operating systems.

📊 **PERFORMANCE**: Wiping operations can take considerable time depending on disk size and number of passes.

## Troubleshooting

### Common Issues
1. **Permission Denied**: Run with `sudo` on Linux/macOS or as Administrator on Windows
2. **Drive Not Detected**: Try refreshing the drive list or check if the drive is properly connected
3. **Operation Fails**: Check the log tab for detailed error messages

### Getting Help
- Check the log output for specific error messages
- Ensure you have the necessary permissions
- Verify that required system tools are installed

---

**DWipe GUI v1.5** - Secure, Simple, Effective
