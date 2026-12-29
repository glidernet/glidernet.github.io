---
title: "Receiver reliability"
description: "Sending email notifications from a receiver."
path: "/ground-stations/reliability/"
section: "ground-stations"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Ground Stations"
    href: "/ground-stations/"
  - label: "Receiver reliability"
    href: "/ground-stations/reliability/"
---

### Send email notifications

Using something like a Raspberry Pi is great, but it often means its located in a hard to get at place, ( top of a hangar ! ), or you have no remote access.

It would be useful if the RPi sent you a regular update of its status etc.

If you are using DHCP, then its somewhat tricky to connect to the picam on the local wlan, as you dont know the ip, but if the RPi could tell you…

This can be done easily using email.

This is a basic guide to setting up email, using Gmail, ( rather than your ISP mail server ), on your RPi, based around these links and some work I did..

[use-gmail-as-a-smarthost](http://www.cyberciti.biz/tips/linux-use-gmail-as-a-smarthost.html)  
[From raspberrypi.org](http://www.raspberrypi.org/phpBB3/viewtopic.php?f=36&t=32077)

## Required software

First install the ssmtp and mutt libraries.

```
sudo apt-get update
sudo apt-get install ssmtp
sudo apt-get install mutt
```

Create a ['new' Gmail account](http://www.google.com/)  
make a note of the username/password as you'll need this for your RPi to send emails.

Configure the /etc/ssmtp/ssmtp.conf file to your gmail settings.

```
nano /etc/ssmtp/ssmtp.conf
```

change the line that includes mail hub to,

```
mailhub=smtp.gmail.com:587
```

add these lines

```
AuthUser=your.account@gmail.com
AuthPass=Your-Gmail-Password

FromLineOverride=YES
UseSTARTTLS=YES
```

and save…

You should now be able to send emails from your RPi.

You can then send emails from cmd line and hence from a bash script..

Either using ssmtp

```
echo "this is a test" | ssmtp -s Subject your.email@your.domain
```

or mutt

```
echo "Email from your RPi" | mutt -a "/home/pi/ocr_pi.png" -s "Insert your subject here "$taken -- your.email@your.domain
```

the ‘echo’ bit is what appears in the body of the email  
the –a bit is to add an attachment  
the –s is the subject….

Its now a 'relatively trivial' task to use a bash script to send an email with whatever contents you want,  
eg local ip, logfiles, disk usage etc and then call that from crontab to send you a daily email.

## Notification scripts

### Example bash script with inline status information

create file in nano

```
nano email_inline.sh
```

Add this code and then save

```
#!/bin/bash
# script to email status information inline

# get the single digit of time, ie 0-9 for file extension
taken=`date "+%a_%x_%R"`

#insert healthcheck commands here
{
echo "####################   IP settings  ##################"
echo "           "
ifconfig eth0
echo "           "
echo "####################   disk usage  ##################"
echo "           "
df -v
echo "           "
echo "####################   usb devices ##################"
echo "           "
lsusb
echo "           "
ls -lrt
} | mutt -s "RPi Health "$taken -- recipient.address@your.domain
```

Now make it executable

```
chmod a+x email_inline.sh
```

Then add it to your crontab ( notes on that to follow, or use MAN ;) )

### Example bash script with attached status file

create file in nano

```
nano email_attachment.sh
```

Add this code and then save

```
#!/bin/bash
# script to email logfiles
# then delete the logfiles to save space

ifconfig eth0 > pi_status.log
df -v >> pi_status.log
lsusb >> pi_status.log

# get the single digit of time, ie 0-9 for file extension
taken=`date "+%a_%x_%R"`

echo -n | mutt -a "/home/pi/pi_status.log" -s "RPi logfiles "$taken -- recipient.address@your.domain

rm -f /home/pi/pi_status.log
```

Now make it executable

```
chmod a+x email_attachment.sh
```

Finally, add it to your crontab


### Prevent SD card corruption

The past showed that the cause of a broken receiver is often a corrupt SD card. This site gives some hints how to prevent the write access which is the main cause for SD card corruption

## SD card quality

A flash cell might write 20,000 times. Load levelling in the controller rotates the wear across lots of cells. To work for a long time, the manufacturer provides spare cells. You buy 16 GB but the card contains 18 GB or 20 GB. A cheap manufacturer saves money by providing only 16.0001 GB.  
Don't buy the cheapest No-Name SD cards. Industrial class cards should be the best for a OGN receiver.

- [swissbit Industrial SD Cards](https://www.mouser.de/new/Swissbit/swissbit-industrial-SD-memory)
- [SanDisk Industrial](https://www.sandisk.co.uk/oem-design/industrial/industrial-cards) (you can buy them from ebay: 8GB ~12€]

## The noatime Mount Flag (caution: for experts only!)

If the partitions are not mounted with the flag "noatime" then every read access is also a write access, because the time of each read is written to the meta-data!  
Change the file "/etc/fstab" and mount the partitions with "noatime"

## Disable Swap mechanism

```
sudo systemctl stop dphys-swapfile
sudo systemctl disable dphys-swapfile
sudo apt-get purge dphys-swapfile
```

## OverlayFS

The OverlayFS makes the SD card read only. You can always enable or disable the read only file system. The only downside is that if you make changes, you have to remember to disable the OverlayFS before, because otherwise all changes will only live until the next reboot. When OverlayFS is enabled, writable memory (visible to the system) drops to just under 500MB for a Raspberry 2 (with 1GB RAM). But that is quite enough for all "normal" log files that occur during operation. When OverlayFS is disabled, the complete SD card is writable as before.

There are many (complicated) ways to install the OverlayFS. Here is a simple way to install the OverlayFS for a Raspberry Pi:

```
cd /sbin
sudo wget https://github.com/ppisa/rpi-utils/raw/master/init-overlay/sbin/init-overlay
sudo wget https://github.com/ppisa/rpi-utils/raw/master/init-overlay/sbin/overlayctl
sudo chmod +x init-overlay overlayctl
sudo mkdir /overlay 
sudo overlayctl install 
sudo reboot
```

Now we can query the status of the OverlayFS:

```
sudo overlayctl status
```

… or enable OverlayFS:

```
sudo overlayctl enable
sudo reboot
```

… or disable OverlayFS

```
sudo overlayctl disable
sudo reboot
```

## log2ram

A good deal of write activity on Unix/Linux systems is done by the various log files. These contain helpful information when debugging but once everything is up-and-running you can probably live without most of them.

The "log2ram" tool will set up a ramdisk to write the log files to. Whenever the system is \*cleanly\* shut down, the recorded log files are transferred to a separate location on the SD card.  
This way, you can inspect them as usual, but won't add to the wear and tear of your SD card. The downside is that in the case of a hardware crash or reset they will be lost and you may miss valuable information on what caused the crash.

[log2ram on Github](https://github.com/azlux/log2ram)

```
cd ~
git clone https://github.com/azlux/log2ram.git
cd log2ram
```

Then follow the instructions in README.md


### Raspberry Pi Increase Stability

## Prevent SD card corruption

</ground-stations/reliability/>

## Activate watchdog (for RPI 2 and more recent)

```
echo "RuntimeWatchdogSec=10s" >> /etc/systemd/system.conf
echo "ShutdownWatchdogSec=4min" >> /etc/systemd/system.conf
```

To check if it working well, to generate a kernel panic: echo c > /proc/sysrq-trigger  
(but this may corrupt your file system)

## Activate watchdog (for RPI A, B, B+)

RPi include an internal watchdog which can reboot RPi if it has crashed.  
To activate it:

```
sudo apt-get install watchdog chkconfig
sudo sh -c "echo 'bcm2708_wdog' >> /etc/modules"
sudo sh -c "echo 'watchdog-device = /dev/watchdog' >> /etc/watchdog.conf"
sudo sh -c "echo 'watchdog-timeout = 15 # Required to prevent cannot set timeout 60 issue on RPi' >> /etc/watchdog.conf"
sudo modprobe bcm2708_wdog
sudo service watchdog start
```

An other interesting watchdog option may be "interface" to monitor trafic on network interface (see "man watchdog.conf" on your RPi). But as network interface name can be wired or wifi we can't provide it as default.  
To confirm watchdog is installed and running type 'sudo service watchdog status'  
It should return confirmation that watchdog is running

## Incrase USB power output (For RPi B+ or RPi 2)

In /boot/config.txt add the following line and then reboot:

```
max_usb_current=1
```

More information are available on: <https://www.raspberrypi.org/forums/viewtopic.php?p=594183#p594183>

## Solder polyfuse (For RPI A or B. Not required for B+ or Pi2)

RPi is protected by a polyfuse. It is very interesting to protect it but has a big drawback: it may have big resistance so reduce available voltage for board.  
See this thread for discussion: <https://groups.google.com/forum/#!topic/openglidernetwork/NsOziIhT8Is>

As most of power supply should have current limitation/shortcut protection we can safely remove this extra protection by soldering a small cable between the 2 ends of polyfuse F3 as visible on flowing picture:

![rpi-polyfuse-soldered.jpg](/images/wiki/raspberry-pi-increase-stability/rpi-polyfuse-soldered.jpg)
