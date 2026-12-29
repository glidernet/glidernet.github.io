---
title: "Other board installation"
description: "rtlsdr-ogn installation on Banana Pi (2018)."
path: "/ground-stations/installation/other-boards/"
section: "ground-stations"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Ground Stations"
    href: "/ground-stations/"
  - label: "Installation"
    href: "/ground-stations/installation/"
  - label: "Other board installation"
    href: "/ground-stations/installation/other-boards/"
---

### Banana Pi Installation

*'Easy'* installation of RTLSDR-OGN (latest) on Banana Pi,  
based on original work done by Paweł Jałocha.

## Install operating system

To start with, download the Image from: [<https://www.bananian.org/download>] There are other distributions available but this is very lightweight and doesn't include a lot of unneeded software.

Once downloaded follow the instructions to install it to your SD card, then plug that into your Banana Pi and power it up.

The BPI should boot up and start flashing like a Christmas Tree. If it is connected to a network it will use DHCP to get an IP address and will start an SSH server. To login use the username 'root' and the password 'pi'

The first step is expanding the file system to fill the memory card

```
/usr/local/bin/raspi-config --expand-rootfs
reboot
```

Then update the operating system

```
wget https://dl.bananian.org/upgrade/bananian-update -O /usr/local/bin/bananian-update
chmod 700 /usr/local/bin/bananian-update
bananian-update

apt-get update
apt-get upgrade
```

Once this has been done reboot and you are ready to install.

## Manual installation of RTLSDR-OGN

This page describes a manual installation of an OGN receiver using an RTL-SDR compatible USB receiver. Some Linux knowledge is assumed: you should be comfortable using the command line, editing configuration files and running commands with sudo.

The usual installation flow is:

- install the SDR and system packages,
- download and unpack RTLSDR-OGN,
- create the receiver configuration,
- set or verify the SDR frequency correction,
- run the receiver manually or install it as a service.

### Before you start

You need:

- a Linux system, commonly a Raspberry Pi or another small board computer,
- an RTL-SDR compatible USB receiver,
- a suitable antenna,
- internet access during installation,
- the receiver location and [APRS receiver name](/ground-stations/naming/) you intend to use.

### Install rtl-sdr

On Debian, Ubuntu, Raspberry Pi OS and similar distributions:

```
sudo apt-get install rtl-sdr
```

For other distributions, see the rtl-sdr software guide: <http://osmocom.org/projects/sdr/wiki/Rtl-sdr#Software>

After plugging the DVB-T/RTL-SDR dongle into the USB port, check that the system can see it:

```
lsusb
dmesg
```

### Prevent kernel modules from claiming the USB dongle

Skip this section if rtl-sdr was installed from the package manager and the dongle works correctly.

Some systems load standard DVB-T television drivers for RTL-SDR dongles. Those drivers can claim the device before rtl-sdr can use it. If the receiver cannot access the dongle, blacklist the DVB-T kernel modules:

```
sudo -s

cat >> /etc/modprobe.d/rtl-glidernet-blacklist.conf <<EOF
blacklist rtl2832
blacklist r820t
blacklist rtl2830
blacklist dvb_usb_rtl28xxu
EOF
```

Reboot after changing the blacklist.

### Install required packages

```
sudo apt-get -y install libconfig9 libjpeg8 libfftw3-dev lynx ntpdate ntp
```

On newer Debian or Raspberry Pi OS releases, libjpeg8 may no longer be available from the package repository. If the command above fails because of libjpeg8, use the workaround in the next section.

### Workaround for newer Debian or Raspberry Pi OS releases

As described in <https://github.com/glidernet/ogn-rf/issues/20>, some newer Raspberry Pi OS and Debian installations cannot install libjpeg8 directly.

On a Raspberry Pi 3 or Raspberry Pi 4 64-bit system, you can install libjpeg8 and an updated RTLSDR-OGN binary manually:

```
sudo apt-get -y install libconfig9 libjpeg-dev libfftw3-dev lynx ntpdate ntp
wget -qO- http://www.ijg.org/files/jpegsrc.v8d.tar.gz | tar -xz
cd jpeg-8d/
./configure --libdir=/usr/lib/ --build=aarch64-unknown-linux-gnu
make
sudo make install
cd ..
rm -fr jpeg-8d/
wget -qO- http://clubhouse.sosaglidingclub.com/ogn/rtlsdr-ogn-bin-arm64-0.2.9_BullsEye.tgz | tar -xz
```

If you used this workaround, skip the next section and continue with "Create the named pipe".

### Download and unpack RTLSDR-OGN

For Raspberry Pi:

```
wget http://download.glidernet.org/rpi-gpu/rtlsdr-ogn-bin-RPI-GPU-latest.tgz
tar xvzf rtlsdr-ogn-bin-RPI-GPU-latest.tgz
```

For other ARM systems:

```
wget http://download.glidernet.org/arm/rtlsdr-ogn-bin-ARM-latest.tgz
tar xvzf rtlsdr-ogn-bin-ARM-latest.tgz
```

Binaries for x86 and x86\_64 targets are also available at <http://download.glidernet.org/>.

### Create the named pipe

Since version 0.2.2, RF reception and decoding are separate processes. They communicate through this FIFO:

```
cd rtlsdr-ogn
mkfifo ogn-rf.fifo
```

### Configure and tune the receiver

Connect the antenna. If the USB dongle was not connected during installation, power the system down, insert the dongle and power it on again.

The receiver must listen on the correct radio frequency. Many newer RTL-SDR dongles include a TCXO and normally need little or no frequency correction. For such dongles, you can usually start with FreqCorr = 0; in the receiver configuration and skip GSM calibration, unless reception results suggest otherwise.

Older or cheaper SDR receivers may use crystals with frequency errors of about +/-50 to 100 ppm. At 868 MHz, a 100 ppm error is about 86.8 kHz, which is significant for receiving aircraft beacons.

RTLSDR-OGN can search across a range of frequencies, but a wide search uses more CPU. On small boards such as a Raspberry Pi, it is better to measure the dongle frequency correction before running the receiver.

If you have an older dongle, an unknown dongle, or poor reception with zero correction, run gsm\_scan:

```
cd rtlsdr-ogn
./gsm_scan --ppm 50 --gain 20
```

In North America, add --gsm-850:

```
./gsm_scan --gsm-850 --ppm 50 --gain 20
```

The tool should receive GSM broadcast channels and report the measured frequency correction. Look for a strong GSM channel, preferably with one or two directly adjacent channels. Adjust --gain and --ppm until reception is stable and the correction measurement is consistent.

GSM signals are strong, so too much gain can make the result worse. The silver dongle from rtl-sdr.com and other TCXO-based dongles normally need a correction close to 0 ppm.

NOTE: In Australia, the 900 MHz mobile network has been decommissioned or reduced in many areas. It may be difficult to run gsm\_scan and get a useful result. A V3 dongle is recommended because it usually needs little or no frequency offset.

### Create the receiver configuration

Rename or copy the example configuration so that the file name matches your receiver location or receiver name, for example LFLE.conf, EPZR.conf or myPlace.conf.

If you are still in the rtlsdr-ogn directory:

```
cp Template.conf myPlace.conf
```

Edit the file:

```
nano myPlace.conf
```

Set at least:

- the frequency correction, often 0 ppm for TCXO dongles or the measured crystal correction for older dongles,
- the GSM frequency used for calibration,
- the receiver geographical position,
- the [APRS receiver name](/ground-stations/naming/).

More details are described in the [receiver configuration file](/ground-stations/configuration/).

NOTE: The receiver gain is configured in the RF.OGN section. A fixed gain can be set with RF.OGN.Gain. Starting from RTLSDR-OGN version 0.3.2, an automatic gain control algorithm is also available. It adjusts the tuner gain to keep the measured input noise within the limits defined by RF.OGN.MinNoise and RF.OGN.MaxNoise, both expressed in dB.

The configuration file uses the libconfig format: settings are organized in nested groups such as RF: { OGN: { ... }; };. For the general syntax rules, see the libconfig manual: [libconfig configuration file grammar](https://hyperrealm.github.io/libconfig/libconfig_manual.html).

NOTE: The FLARM frequency in North America, South America and Israel is different from the European frequency plan. In those regions, add the following line inside the RF block of your receiver configuration file, otherwise the station will not receive the local FLARM frequency:

```
FreqPlan = 2;
```

### Install RTLSDR-OGN as a service

If you do not want to start the receiver manually after each boot, install it as a service:

```
sudo apt-get -y install procserv telnet
sudo wget http://download.glidernet.org/common/service/rtlsdr-ogn -O /etc/init.d/rtlsdr-ogn
sudo wget http://download.glidernet.org/common/service/rtlsdr-ogn.conf -O /etc/rtlsdr-ogn.conf
sudo chmod +x /etc/init.d/rtlsdr-ogn
sudo update-rc.d rtlsdr-ogn defaults
```

Edit the service configuration:

```
sudo nano /etc/rtlsdr-ogn.conf
```

Replace SampleConfigurationFileNameToChange.conf with the name of your receiver configuration file. Replace pi with your actual Linux user name.

The path used by the service points to rtlsdr-ogn. This is a symbolic link to the actual version-specific installation directory.

Start the service:

```
sudo service rtlsdr-ogn start
```

When the service starts, it waits for time synchronization through NTP. On a freshly booted Raspberry Pi this can take some time.

The service will now start automatically at the next boot.

If you need to run gsm\_scan again, stop the service first:

```
sudo service rtlsdr-ogn stop
cd rtlsdr-ogn
./gsm_scan --ppm 50 --gain 20
```

### Check receiver output

Receiver decoding output is available with:

```
telnet localhost 50000
```

APRS data output is available with:

```
telnet localhost 50001
```

### Final steps

Please add your new receiver to the [receiver list](/ground-stations/receivers/).

See also: [increase Raspberry Pi stability](/ground-stations/reliability/).

### Optional: RTL-SDR.com V3 bias-T support

The RTL-SDR.com V3 dongle has a built-in bias-T circuit that can supply power to a preamplifier. This is optional. Use this section only if you need software-controlled bias-T power.

Bias-T support requires the RTL-SDR.com driver:

```
sudo apt-get -y install git g++ gcc make cmake build-essential libconfig-dev libjpeg-dev libusb-1.0-0-dev
git clone https://github.com/rtlsdrblog/rtl-sdr-blog
cd rtl-sdr-blog
mkdir build
cd build
cmake ..
make
sudo make install

sudo apt-get remove --purge rtl-sdr
sudo apt-get autoremove
```

To activate bias-T power, add BiasTee = 1; inside the RF block of your receiver configuration file, for example myPlace.conf:

```
RF:
{
  FreqCorr = +0;
  BiasTee = 1;

  OGN:
  {
    Gain = 22.9;
    # For RTLSDR-OGN 0.3.2 and later, automatic gain control can use MinNoise and MaxNoise instead of a fixed Gain.
  };
};
```

Valid gain settings are:

```
0.0 0.9 1.4 2.7 3.7 7.7 8.7 12.5 14.4 15.7 16.6 19.7 20.7 22.9 25.4 28.0 29.7 32.8 33.8 36.4 37.2 38.6 40.2 42.1 43.4 43.9 44.5 48.0 49.6
```


### Installation Notes for Gentoo Linux

Say you have installed a Gentoo box and want to turn it into a receiver. The main Portage tree does not feature the necessary ebuilds, but you can find them in the [Bitcetera overlay](https://github.com/svoop/bitcetera-overlay). First of all, you have to [install Layman](https://wiki.gentoo.org/wiki/Layman) to get access to the Gentoo overlay repository.

Now add the Bitcetera overlay and install the ebuild:

```
layman -a bitcetera
echo "media-radio/rtlsdr-ogn" >> /etc/portage/package.keywords
echo "net-misc/procserv" >> /etc/portage/package.keywords
emerge -av media-radio/rtlsdr-ogn
vi /etc/rtlsdr-ogn.conf   # configure your receiver
/etc/init.d/rtlsdr-ogn start
```

You can check the operation with:

```
telnet localhost 50000   # RF activity
telnet localhost 50001   # decoder activity
```

Once everything works as planned, make sure the receiver is started at boot time:

```
rc-update rtlsdr-ogn default
```

By the way, the Bitcetera overlay contains the "media-radio/rtlsdr-airband" ebuild as well, an [AM demodulator to relay radio voice communication to an Icecast server](https://github.com/szpajder/RTLSDR-Airband). It is possible to use two RTL DVB-T dongles at the same time, one for OGN and another one for Airband.


### Odroid C1 Installation

This is a quick installation guide for ODROID-C1/C1+, but it should also work for other ODROIDS such as C4 etc. Please refer to the [comprehensive installation guide for ODROID-U3](/ground-stations/installation/other-boards/) for more details and explications.

## Install OS

1. Download [ODROID Etcher](https://github.com/awesometic/odroid-etcher/releases)  
2. Flash minimal Ubuntu to the eMMC card  
3. Put the eMMC card in your ODROID-C1  
4. Boot the ODROID-C1

## Install OGN

Login as user root (default password: odroid):

```
# Set new, strong root password NOW!
passwd

# Prepare USB permissions
groupadd usb
echo 'SUBSYSTEM=="usb", MODE="0660", GROUP="plugdev"' > /etc/udev/rules.d/00-usb.rules
udevadm control --reload-rules

# Create OGN user incl. strong password
useradd -c "OGN" -m -G users,plugdev,sudo ogn
passwd ogn

# Update OS
apt-get update
apt-get upgrade

# Disable SSH
systemctl disable ssh.service
# NOTE: Only skip this step if you know how to configure SSH properly and securely!

reboot
```

Login as user ogn:

```
# Install required software packages
sudo apt-get -y install rtl-sdr libconfig9 libjpeg8 libfftw3-dev lynx ntpdate ntp

# Check RDL-SDR USB dongle
lsusb
# NOTE: plug in the RTL-SDR USB dongle
lsusb
# NOTE: the RTL-SDR USB dongle must be listed now

# Install OGN software
wget http://download.glidernet.org/arm/rtlsdr-ogn-bin-ARM-latest.tgz
tar xvf rtlsdr-ogn-bin-ARM-latest.tgz
rm *.tgz
cd rtlsdr-ogn
mkfifo ogn-rf.fifo
# NOTE: subsequently replace XXXX with the ICAO code of your airfield e.g. LFNT
cp Template.conf XXXX.conf
# NOTE: check the OGN wiki for how to tweak the configuration according to your needs
pico XXXX.conf

# Install service
sudo apt-get -y install procserv telnet
sudo wget http://download.glidernet.org/common/service/rtlsdr-ogn -O /etc/init.d/rtlsdr-ogn
sudo wget http://download.glidernet.org/common/service/rtlsdr-ogn.conf -O /etc/rtlsdr-ogn.conf
sudo sed -i "s/50000.*/50000 ogn \/home\/ogn\/rtlsdr-ogn .\/ogn-rf XXXX.conf/" /etc/rtlsdr-ogn.conf
sudo sed -i "s/50001.*/50001 ogn \/home\/ogn\/rtlsdr-ogn .\/ogn-decode XXXX.conf/" /etc/rtlsdr-ogn.conf
sudo chmod +x /etc/init.d/rtlsdr-ogn
sudo update-rc.d rtlsdr-ogn defaults

# Start service
sudo service rtlsdr-ogn start
```

To check whether all works fine:

```
telnet localhost 50000
telnet localhost 50001
```


### Odroid-U3 Installation

*'Easy'* installation of RTLSDR-OGN on Odroid-U3

## Get the latest ubuntu image for odroid

and expand partition thanks to

```
sudo odroid-config
```

## Upgrade OS (Ubuntu 14.04 LTS after upgrade)

```
sudo apt-get update
sudo apt-get upgrade
do-release-upgrade
sudo reboot
```

## Manual installation of RTLSDR-OGN

This page describes a manual installation of an OGN receiver using an RTL-SDR compatible USB receiver. Some Linux knowledge is assumed: you should be comfortable using the command line, editing configuration files and running commands with sudo.

The usual installation flow is:

- install the SDR and system packages,
- download and unpack RTLSDR-OGN,
- create the receiver configuration,
- set or verify the SDR frequency correction,
- run the receiver manually or install it as a service.

### Before you start

You need:

- a Linux system, commonly a Raspberry Pi or another small board computer,
- an RTL-SDR compatible USB receiver,
- a suitable antenna,
- internet access during installation,
- the receiver location and [APRS receiver name](/ground-stations/naming/) you intend to use.

### Install rtl-sdr

On Debian, Ubuntu, Raspberry Pi OS and similar distributions:

```
sudo apt-get install rtl-sdr
```

For other distributions, see the rtl-sdr software guide: <http://osmocom.org/projects/sdr/wiki/Rtl-sdr#Software>

After plugging the DVB-T/RTL-SDR dongle into the USB port, check that the system can see it:

```
lsusb
dmesg
```

### Prevent kernel modules from claiming the USB dongle

Skip this section if rtl-sdr was installed from the package manager and the dongle works correctly.

Some systems load standard DVB-T television drivers for RTL-SDR dongles. Those drivers can claim the device before rtl-sdr can use it. If the receiver cannot access the dongle, blacklist the DVB-T kernel modules:

```
sudo -s

cat >> /etc/modprobe.d/rtl-glidernet-blacklist.conf <<EOF
blacklist rtl2832
blacklist r820t
blacklist rtl2830
blacklist dvb_usb_rtl28xxu
EOF
```

Reboot after changing the blacklist.

### Install required packages

```
sudo apt-get -y install libconfig9 libjpeg8 libfftw3-dev lynx ntpdate ntp
```

On newer Debian or Raspberry Pi OS releases, libjpeg8 may no longer be available from the package repository. If the command above fails because of libjpeg8, use the workaround in the next section.

### Workaround for newer Debian or Raspberry Pi OS releases

As described in <https://github.com/glidernet/ogn-rf/issues/20>, some newer Raspberry Pi OS and Debian installations cannot install libjpeg8 directly.

On a Raspberry Pi 3 or Raspberry Pi 4 64-bit system, you can install libjpeg8 and an updated RTLSDR-OGN binary manually:

```
sudo apt-get -y install libconfig9 libjpeg-dev libfftw3-dev lynx ntpdate ntp
wget -qO- http://www.ijg.org/files/jpegsrc.v8d.tar.gz | tar -xz
cd jpeg-8d/
./configure --libdir=/usr/lib/ --build=aarch64-unknown-linux-gnu
make
sudo make install
cd ..
rm -fr jpeg-8d/
wget -qO- http://clubhouse.sosaglidingclub.com/ogn/rtlsdr-ogn-bin-arm64-0.2.9_BullsEye.tgz | tar -xz
```

If you used this workaround, skip the next section and continue with "Create the named pipe".

### Download and unpack RTLSDR-OGN

For Raspberry Pi:

```
wget http://download.glidernet.org/rpi-gpu/rtlsdr-ogn-bin-RPI-GPU-latest.tgz
tar xvzf rtlsdr-ogn-bin-RPI-GPU-latest.tgz
```

For other ARM systems:

```
wget http://download.glidernet.org/arm/rtlsdr-ogn-bin-ARM-latest.tgz
tar xvzf rtlsdr-ogn-bin-ARM-latest.tgz
```

Binaries for x86 and x86\_64 targets are also available at <http://download.glidernet.org/>.

### Create the named pipe

Since version 0.2.2, RF reception and decoding are separate processes. They communicate through this FIFO:

```
cd rtlsdr-ogn
mkfifo ogn-rf.fifo
```

### Configure and tune the receiver

Connect the antenna. If the USB dongle was not connected during installation, power the system down, insert the dongle and power it on again.

The receiver must listen on the correct radio frequency. Many newer RTL-SDR dongles include a TCXO and normally need little or no frequency correction. For such dongles, you can usually start with FreqCorr = 0; in the receiver configuration and skip GSM calibration, unless reception results suggest otherwise.

Older or cheaper SDR receivers may use crystals with frequency errors of about +/-50 to 100 ppm. At 868 MHz, a 100 ppm error is about 86.8 kHz, which is significant for receiving aircraft beacons.

RTLSDR-OGN can search across a range of frequencies, but a wide search uses more CPU. On small boards such as a Raspberry Pi, it is better to measure the dongle frequency correction before running the receiver.

If you have an older dongle, an unknown dongle, or poor reception with zero correction, run gsm\_scan:

```
cd rtlsdr-ogn
./gsm_scan --ppm 50 --gain 20
```

In North America, add --gsm-850:

```
./gsm_scan --gsm-850 --ppm 50 --gain 20
```

The tool should receive GSM broadcast channels and report the measured frequency correction. Look for a strong GSM channel, preferably with one or two directly adjacent channels. Adjust --gain and --ppm until reception is stable and the correction measurement is consistent.

GSM signals are strong, so too much gain can make the result worse. The silver dongle from rtl-sdr.com and other TCXO-based dongles normally need a correction close to 0 ppm.

NOTE: In Australia, the 900 MHz mobile network has been decommissioned or reduced in many areas. It may be difficult to run gsm\_scan and get a useful result. A V3 dongle is recommended because it usually needs little or no frequency offset.

### Create the receiver configuration

Rename or copy the example configuration so that the file name matches your receiver location or receiver name, for example LFLE.conf, EPZR.conf or myPlace.conf.

If you are still in the rtlsdr-ogn directory:

```
cp Template.conf myPlace.conf
```

Edit the file:

```
nano myPlace.conf
```

Set at least:

- the frequency correction, often 0 ppm for TCXO dongles or the measured crystal correction for older dongles,
- the GSM frequency used for calibration,
- the receiver geographical position,
- the [APRS receiver name](/ground-stations/naming/).

More details are described in the [receiver configuration file](/ground-stations/configuration/).

NOTE: The receiver gain is configured in the RF.OGN section. A fixed gain can be set with RF.OGN.Gain. Starting from RTLSDR-OGN version 0.3.2, an automatic gain control algorithm is also available. It adjusts the tuner gain to keep the measured input noise within the limits defined by RF.OGN.MinNoise and RF.OGN.MaxNoise, both expressed in dB.

The configuration file uses the libconfig format: settings are organized in nested groups such as RF: { OGN: { ... }; };. For the general syntax rules, see the libconfig manual: [libconfig configuration file grammar](https://hyperrealm.github.io/libconfig/libconfig_manual.html).

NOTE: The FLARM frequency in North America, South America and Israel is different from the European frequency plan. In those regions, add the following line inside the RF block of your receiver configuration file, otherwise the station will not receive the local FLARM frequency:

```
FreqPlan = 2;
```

### Install RTLSDR-OGN as a service

If you do not want to start the receiver manually after each boot, install it as a service:

```
sudo apt-get -y install procserv telnet
sudo wget http://download.glidernet.org/common/service/rtlsdr-ogn -O /etc/init.d/rtlsdr-ogn
sudo wget http://download.glidernet.org/common/service/rtlsdr-ogn.conf -O /etc/rtlsdr-ogn.conf
sudo chmod +x /etc/init.d/rtlsdr-ogn
sudo update-rc.d rtlsdr-ogn defaults
```

Edit the service configuration:

```
sudo nano /etc/rtlsdr-ogn.conf
```

Replace SampleConfigurationFileNameToChange.conf with the name of your receiver configuration file. Replace pi with your actual Linux user name.

The path used by the service points to rtlsdr-ogn. This is a symbolic link to the actual version-specific installation directory.

Start the service:

```
sudo service rtlsdr-ogn start
```

When the service starts, it waits for time synchronization through NTP. On a freshly booted Raspberry Pi this can take some time.

The service will now start automatically at the next boot.

If you need to run gsm\_scan again, stop the service first:

```
sudo service rtlsdr-ogn stop
cd rtlsdr-ogn
./gsm_scan --ppm 50 --gain 20
```

### Check receiver output

Receiver decoding output is available with:

```
telnet localhost 50000
```

APRS data output is available with:

```
telnet localhost 50001
```

### Final steps

Please add your new receiver to the [receiver list](/ground-stations/receivers/).

See also: [increase Raspberry Pi stability](/ground-stations/reliability/).

### Optional: RTL-SDR.com V3 bias-T support

The RTL-SDR.com V3 dongle has a built-in bias-T circuit that can supply power to a preamplifier. This is optional. Use this section only if you need software-controlled bias-T power.

Bias-T support requires the RTL-SDR.com driver:

```
sudo apt-get -y install git g++ gcc make cmake build-essential libconfig-dev libjpeg-dev libusb-1.0-0-dev
git clone https://github.com/rtlsdrblog/rtl-sdr-blog
cd rtl-sdr-blog
mkdir build
cd build
cmake ..
make
sudo make install

sudo apt-get remove --purge rtl-sdr
sudo apt-get autoremove
```

To activate bias-T power, add BiasTee = 1; inside the RF block of your receiver configuration file, for example myPlace.conf:

```
RF:
{
  FreqCorr = +0;
  BiasTee = 1;

  OGN:
  {
    Gain = 22.9;
    # For RTLSDR-OGN 0.3.2 and later, automatic gain control can use MinNoise and MaxNoise instead of a fixed Gain.
  };
};
```

Valid gain settings are:

```
0.0 0.9 1.4 2.7 3.7 7.7 8.7 12.5 14.4 15.7 16.6 19.7 20.7 22.9 25.4 28.0 29.7 32.8 33.8 36.4 37.2 38.6 40.2 42.1 43.4 43.9 44.5 48.0 49.6
```

## Optional: Install automatic updater

If you have followed the instructions above you can install the automatic update script. This script runs every night at a random time between 11pm and 6am and should work fine as long as the device is powered up at that point in time. If an update is installed it will restart the Flarm service.

```
curl http://ognconfig.onglide.com/files/v2.0/update -o update ;
chmod +x update
sudo ./update
```

This will print some information about your configuration, and it may re-install the rtlsdr-ogn software so that the installation environment is known.

If you don't want it to start the Flarm receiver after applying updates run **sudo crontab -u root -e** and add a **-i** after the update script. This could be useful if your Odroid runs other things at night!

It should print the following if it has correctly installed itself.

```
Checking automatic updater is installed... installed.
```


### RK3188 Installation

Based on original work done by Paweł Jałocha.  
Complementary instruction for HDMI Android TV dongles with Rockchip RK3188 processor.  
Please be aware that this is a much more complex install than the ODROID U3 or PI. These instructions assume that you have access to a Windows machine. It is possible to do the Flashing from inside VMWare (that is how I did it).

![rockchip-rk3188-mini-pc-2.jpg](/images/wiki/wiki-rk3188-installation/rockchip-rk3188-mini-pc-2.jpg)

## Outstanding issues

- WiFi doesn't appear to be recognised, I believe the RADXA board that this kernel is for doesn't use the same WiFi chip or doesn't support WiFi.
- Changing the default passwords seems to prevent the device from rebooting

## Download the distribution for the RK3188

Download the correct version for you device from the list on this page:

[Images](https://plus.google.com/+IanMORRISON/posts/P6TNn3sisa2)

This image needs to be copied to a suitably sized SD card using a disk imaging program (see the instruction for the PI for help)

It is also possible that you will need to update the firmware on your device to allow it to boot from an SD card. There are instructions on how to do this on the web, or email [melissa-rk3188@littlebluecar.co.uk](mailto:melissa-rk3188@littlebluecar.co.uk) if you need help.

The SDR Stick and the Ethernet plug into the normal looking USB port on the short side of the device. I used a powered HUB as it didn't appear to power both my Ethernet adapter and the RTL card properly.

## Network Connection

The best way to configure and run this device is to use an Ethernet connection. Unfortunately the RK3188 I have didn't come with an Ethernet port, though I believe there are other dongles that do.

The installation will automatically DHCP onto a network if you have a supported USB/Ethernet adapter. (My apple 100mbit one is supported, my old Netgear EA101 is not)

It will also start an ssh server so you can ssh in using the he default username of linuxium with a password of p (a single lowercase letter 'p')

## Basic stuff

Set the timezone and expand the partition (the default is too small to upgrade packages with)

```
dpkg-reconfigure tzdata
echo -e "d\nn\np\n1\n81921\n\nw" | sudo fdisk /dev/mmcblk0
sudo reboot
```

When it has rebooted, complete the resizing

```
sudo resize2fs /dev/mmcblk0p1
```

## Upgrade OS and firmware

This does not appear to update the linux install but it will update the list of packages

```
sudo apt-get update
sudo apt-get dist-upgrade
sudo apt-get upgrade
```

## Install tool to help with WiFi

If you are going to use WiFi to connect to your network then you probably want to install wicd

## Install rtl-sdr driver

There is a more detailed guide here, <http://sdr.osmocom.org/trac/wiki/rtl-sdr> or you can just type the commands below:

```
sudo apt-get -y install git cmake libusb-1.0-0-dev
git clone git://git.osmocom.org/rtl-sdr.git
cd rtl-sdr/
mkdir build
cd build
cmake ../ -DCMAKE_INSTALL_PREFIX=/usr -DINSTALL_UDEV_RULES=ON
make
sudo make install
sudo ldconfig
cd ../..
```

You need to add to the udev rules as install seems to fail

[here](http://www.instructables.com/id/rtl-sdr-on-Ubuntu/step3/Setup-udev-rules/)

Now, once the DVB-T dongle is plugged into the USB port, you should find a corresponding message in **dmesg**

## Install required packages

```
sudo apt-get -y install libconfig-dev fftw3-dev libjpeg-dev
```

## Download the binary and unpack it

```
wget http://download.glidernet.org/arm/rtlsdr-ogn-bin-ARM-latest.tgz
tar xvzf rtlsdr-ogn-bin-ARM-latest.tgz
cd rtlsdr-ogn
sudo chown root gsm_scan
sudo chmod a+s gsm_scan
sudo chown root rtlsdr-ogn
sudo chmod a+s  rtlsdr-ogn
```

Next step is powering it down

```
sudo shutdown -P now
```

insert the USB DVB-T stick and remove and replace power to turn it on..  
Attach your aerial.

## Receiver configuration and tuning for best performance

The very first thing you need in order to receive the signals is to be on the correct radio frequency.  
Cheap SDR receivers use cheap crystals and their frequency tolerance is about +/-50-100ppm.  
At 868MHz 100ppm error makes you 86.8kHz away from the correct frequency, while frequency deviation for FLARM signals is +/-50kHz.  
Technically, the software receiver can search a wide range of frequencies for radio packets but this inflicts lot of CPU, thus can only be done for stronger CPU boards, but not for Raspberry PI.  
Thus you need to know how much off is the crystal of your DBV-T dongle before you proceed.

You can measure the crystal with the gsm\_scan tool, run it like this:

```
cd rtlsdr-ogn
./gsm_scan --ppm 50 --gain 20
```

it should receive some GSM broadcast channels and measure the frequency correction.  
Notice the GSM frequency with a strong broadcast channel, even better: with one or two directly adjacent channels.  
Adjust the gain (--gain) and initial crystal correction (--ppm) for best reception of as many as possible channels with consistent correction measurement.  
GSM signals are very strong, thus too much gain is not good. You need to find an optimal setting here.

Rename the **Example.conf** so that the name corresponds to your receiver's location (e.g. LFLE.conf, EPZR.conf, myPlace.conf) end edit the file, to set-up the receiver:  
enter your crystal correction, GSM frequency for calibration, geographical position, [APRS name](/ground-stations/naming/). (You will find more details about receiver's configuration [here](/ground-stations/configuration/))

## Run the receiver

./rtlsdr-ogn<your config file>

to stop it, press Ctrl-C a few times and wait few seconds.

## Install as service

If you don't want to start the receiver by hand every time the RPI boots, then install it as a service:

```
sudo apt-get -y install procserv telnet ntp ntpdate
sudo wget 'http://download.glidernet.org/common/service/rtlsdr-ogn' -O /etc/init.d/rtlsdr-ogn
sudo wget 'http://download.glidernet.org/common/service/rtlsdr-ogn.conf' -O /etc/rtlsdr-ogn.conf
sudo chmod +x /etc/init.d/rtlsdr-ogn
sudo update-rc.d rtlsdr-ogndefaults
```

You will need to edit /etc/rtlsdr-ogn.conf to changing the word pi to rock! [Update](/ground-stations/configuration/) /etc/rtlsdr-ogn.conf according to your configuration.

```
sudo service rtlsdr-ognstart
```

*Remark: When the service starts it waits for time synchronisation (NTP). It will take 4 minutes and may take up to 30mn on just booted device. Gossip says if you install **ntpdate** it synchronizes much faster.*

Your service is now running and will start automatically at next boot.  
You can see console output of your receiver at any time with:

```
telnet localhost 50000
```

## And to finalize

- Change your password by running passed **note changing passwords may prevent desktop starting, so make sure you have hdmi/keyboard access… I'll try and figure out what the problem is when I get HDMI!!**

```
passwd
```

- Change the root password by running sudo passed root

```
sudo passwd root
```

- Regenerate your ssh keys (They appear to be the same for all users of the same image)

```
sudo rm /etc/ssh/ssh_host*
sudo /usr/bin/ssh-keygen -A
```

- Please don't forget to add your new receiver to the [receiver list](/ground-stations/receivers/).

## Performance

The tested device proves to have nice performance. OK, it is a bit weaker than Odroid U3, however the difference is not big. See the [CPU Boards - performance comparison](/ground-stations/hardware/) tests results.
