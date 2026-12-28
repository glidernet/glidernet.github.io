---
title: "Client libraries"
description: "Java client, commons, gateway and gateway-web documentation."
path: "/developers/clients/"
section: "developers"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Developers"
    href: "/developers/"
  - label: "Client libraries"
    href: "/developers/clients/"
---

## Building ogn-gateway-java

# Building the gateway (from cmd-line)

In order to build the gateway (and its auxiliary libraries) you need to have in your build system installed and configured:

- JDK 1.8+  
- Apache Maven (3.0.3+)

The easiest way to check if JDK is already installed (and correctly configured) in your system is to open a console (linux) or a cmd prompt (windows) and type:

```
javac -version
```

which - if JDK is correctly configured (i.e. installed + **JAVA\_HOME** env. variable set + **JAVA\_HOME/bin** in the *Path* ) should print out something like:

```
javac 1.8.0_121
```

Unless you see such an output your JDK is not correctly configured. Please [install and configure JDK](http://docs.oracle.com/javase/7/docs/webnotes/install/) before continuing.

Similarly, for maven, type:

```
mvn -version
```

If maven is correctly configured (i.e installed + **M2\_HOME** env. variable set + **M2\_HOME/bin** in the *Path*) it should result with something like:

```
Apache Maven 3.1.0 (893ca28a1da9d5f51ac03827af98bb730128f9f2; 2013-06-28 04:15:2+0200)
Maven home: C:\maven\apache-maven-3.0.3
Java version: 1.8.0_121, vendor: Oracle Corporation
Java home: C:\Program Files\Java\jdk1.8\jre
```

Unless you see such an output, Apache Maven is not correctly configured. Please refer to [downloading and installing Maven](http://maven.apache.org/download.cgi) before continuing.

---

OK, so JDK and Maven are there, time to build the gateway. Since ogn-gatway-java depends on ogn-commons-java and ogn-client-java you need to build all three modules in the following order:

1. [ogn-commons-java](/developers/clients/#ogn-commons-java)
2. [ogn-client-java](/developers/clients/#ogn-client-java)
3. [ogn-gateway-java](/developers/clients/#ogn-gateway-java)

All you need to do is:  
1. Checkout each of the modules from [OGN github](http://github.com/glidernet)  
2. For modules 1) and 2) : enter their root folder and type:

```
mvn install
```

  
This will build, test and install artifacts 1) and 2) into maven local repository.  
3. Enter root folder of ogn-gateway-java module and type:

```
mvn package
```

This will build, test and produce a deployable **tar.gz** with all the gateway needs inside the **target** folder. Voila! The gateway is ready for deployment!

## building a docker image

*Optional*  
If you have docker installed on your machine and wish to build and register a ogn-gateway-java docker image in your local registry, call:

```
mvn -P docker clean install
```

# Deploying the gateway (on a linux system)

1. Use SCP/FTP (or whichever tool you like) to copy over the ong-gateway's tar.gz to the host where the gateway is supposed to run.  
2. untar the tar.gz (*tar -zxf*) to the destination location ( e.g. ~/ogn/ogn-gateway )  
3. enter the ogn-gateway/conf subfolder and create two files inside: *jmxremote.access* and *jmxremote.passwd*. Make sure they have limited access rights! ( chmod 600 ) (won't work otherwise!)

*Explanation:* these two files contain usernames and credentials for remote access via JMX. Therefore they cannot be part of the deployable tar.gz and need to be created manually (or -even better - kept locally somewhere in the local filesystem and copied over to the ogn-gateway/conf right after untarring the tar.gz )  
The content of the files should be following:  
jmxremote.access :

```
ognjmx readonly
ognadm readwrite
```

jmxremote.passwd :

```
ognjmx the-password-you-want-to-set-for-this-user
ognadm the-password-you-want-to-set-for-this-user
```

Remember to "chmod 600" the two files ;-)

# Launching the gateway

Prerequirements:

- the gateway needs JRE 1.8+ to be installed on the machine where it is supposed to run
- export OGN\_HOME env. variable setting the location of all OGN modules. Preferably put the export it into your .bashrc Note: Unless set the startup script will take the default value i.e. ~/ogn

Start the gateway using the **ogn-gateway-sh** script you will find inside the gateway's root folder. There are following options:

```
[ognuser@ognhost ogn-gateway]$ ./ogn-gateway.sh
*****************************************************************************
 usage:
 ./ogn-gateway.sh start|stop|restart|status
*****************************************************************************
```

# The structure of the gateway once deployed

Once unpacked the gateway presents a following structure:

```
[ognuser@ognhost ogn-gateway]$ ls -1
conf
lib
log
ogn-gateway.sh
plugins
tmp
version.txt
```

- **conf**

The configuration folder. It contains the gateway.properties configuration file , logging configuration file (log4j.xml ) + JMX remote access credential files (jmxremote.access, jmxremote.passwd)

- **lib**

Contains all libraries required by the gateway to work (ogn stuff + 3rd parties)

- **log**

The folder where the log files are stored

- **plugins**

The container folder for the OGN gateway's forwarding plugins (e.g plugin for FR24, plugin for live.glidernet.org,…)

- **tmp**

Tmp folder, e.g. for storring the pid lock file

- **version.txt**

Contains the gateway's version number as defined in the project's pom.xml, e.g: 1.0.0-SNAPSHOT


## Subscribing to OGN data using Perl

# Subscribing to OGN beacons (by Mel)

Requirements

<http://search.cpan.org/dist/Ham-APRS-FAP/IS.pm>  
<http://search.cpan.org/dist/Ham-APRS-FAP/FAP.pm>

```
#!/usr/bin/perl -w                                                                                                                                                                                                                
 
use strict;
use Ham::APRS::IS;
use Ham::APRS::FAP qw(parseaprs);
use Data::Dumper;
 
print "connecting to server\n";
my $is = new Ham::APRS::IS('aprs.glidernet.org:14580', 'PerlEx', 'appid' => 'Perl Example App', 'filter'=>'r/+45.557/+5.976/201.4');
$is->connect('retryuntil' => 3) || die "Failed to connect: $is->{error}";
 
my $lastkeepalive = time();
 
while($is->connected()) {
 
    # make sure we send a keep alive every 240 seconds or so                                                                                                                                                                      
    my $now = time();
    if( $now - $lastkeepalive > 240 ) {
        $is->sendline('# example code');
        $lastkeepalive = $now;
    }
 
    # read the line from the server                                                                                                                                                                                               
    my $line = $is->getline();
    next if (!defined $line);
 
    # parse the aprs packet                                                                                                                                                                                                       
    my %packetdata;
    my $retval = parseaprs($line, \%packetdata);
 
    # and display it on the screen                                                                                                                                                                                                
    if ($retval == 1) {
        print Dumper( \%packetdata );
    }
}
 
$is->disconnect() || die "Failed to disconnect: $is->{error}";
```


## Subscribing to OGN data using Python

# python-ogn-client

Repository: <https://github.com/glidernet/python-ogn-client>  
PyPI: <https://pypi.python.org/pypi/ogn-client>

A python3 module for the Open Glider Network. It can be used to connect to the OGN-APRS-Servers and to parse APRS-/OGN-Messages.

## Usage

### Parser

Parse APRS/OGN packet.

```
from ogn.parser import parse_aprs, parse_ogn_beacon
from datetime import datetime
 
beacon = parse_aprs("FLRDDDEAD>APRS,qAS,EDER:/114500h5029.86N/00956.98E'342/049/A=005524 id0ADDDEAD -454fpm -1.1rot 8.8dB 0e +51.2kHz gps4x5",
                    reference_date=datetime(2016,1,1,11,46))
beacon.update(parse_ogn_beacon(beacon['comment']))
```

### APRS-Client

Connect to OGN and display all incoming beacons.

```
from ogn.client import AprsClient
from ogn.parser import parse_aprs, parse_ogn_beacon, ParseError
 
def process_beacon(raw_message):
    if raw_message[0] == '#':
        print('Server Status: {}'.format(raw_message))
        return
 
    try:
        beacon = parse_aprs(raw_message)
        beacon.update(parse_ogn_beacon(beacon['comment']))
 
        print('Received {beacon_type} from {name}'.format(**beacon))
    except ParseError as e:
        print('Error, {}'.format(e.message))
 
client = AprsClient(aprs_user='N0CALL')
client.connect()
 
try:
    client.run(callback=process_beacon, autoreconnect=True)
except KeyboardInterrupt:
    print('\nStop ogn gateway')
    client.disconnect()
```

# ogn-python

Repository: <https://github.com/glidernet/ogn-python>

A full featured gateway with built-in database.  
It uses ogn-client to connect to OGN and to save all received beacons into a database with SQLAlchemy.  
Other submodules process this data afterwards.  
To schedule tasks like fetching data from ddb, Celery with Redis is used.  
More examples can be found at [ogn-python/wiki/Examples](https://github.com/glidernet/ogn-python/wiki/Examples).

This example connects with the default database from ogn-python and shows the sum of received messages per receiver in the last hour:

```
from datetime import datetime, timedelta
from sqlalchemy import func
 
from ogn.model import AircraftBeacon
from ogn.commands.dbutils import session
 
def show_last_hour():
    query = session.query(AircraftBeacon.receiver_name, func.count(AircraftBeacon.id)) \
        .filter(AircraftBeacon.timestamp > (datetime.utcnow() - timedelta(hours=1))) \
        .group_by(AircraftBeacon.receiver_name) \
        .order_by(AircraftBeacon.receiver_name)
 
    for [receiver_name, message_count] in query.all():
        print("{0:9s}: {1:5d}".format(receiver_name, message_count))
 
if __name__ == '__main__':
    show_last_hour()
```

# Subscribing to OGN Beacons in Python with libfap (by tobiz)

## Overview

This Python code illustrates how to access an OGN Beacon, read data lines and parse them into fields.  
Parsing of fields is done by libfap.py which is available in github. A version of libfap.py is included here  
since at the time of writing the github version has an error, this is being rectified (the libfap.py author has been advised). An amended version  
of libfap.py is temporarily included to simplify running the example.

The code shows that to maintain a socket connection to an OGN Beacon a 'keepalive' must be sent at time intervals  
less than 30 minutes. Failure to do so will result in zero length lines being returned. The socket can be configured  
as 'Readonly' even if a 'keepalive' write is used.

This code is offered as an illustration of how to contact and access an OGN Beacon in Python, it is not definitive and may contain errors (although it has received limited testing). Corrections and/or modifications are welcome.

### Developments: OGN-Flight-Logger

An application, based on this example is under development in github, see [OGN Flight Logger V2](http://github.com/tobiz/OGN-Flight-Logger_V2). This application intends to log all flight durations and maximum altitudes attained during each flight of a specified fleet at a nominated location to an SQLite3 database. It is in development as an Eclipse PyDev project.

OGN Flight Logger is now operational and can be used to output on a daily basis a list of flights, their registration, start, finish times, duration and maximum altitude attained as a .csv file. V2 has been enhanced to include a set of track points for each flight as .gpx and/or .igc files for each flight; this now available in github. An option has been added to deleted flight and track .csv/.igc files after a specified number of days.

## Dependencies

To run this example code the following Python modules and other libraries must be installed in addition to the standard ones:

### Python

1. ctypes
2. libfap.py (the github version should be used when it has been corrected and the version in this example removed)

### Other

1. libfap (the 'c' library is used by libfap.py)

## Notes concerning the code

The following notes concerning the fuction of the code are provided to assist in getting it to work.

1. the git hub version of libfap.py loads libfap as 'libfap.so'. However it has been found that as of this website libfap (under ubuntu 14.04) installs as 'libfap.so.6', hence the change to the first few lines below (it is assumed no change is needed for use under Windows);
2. in the main body of the example, see 'ogn\_main.py', you should change the value of FILTER to whatever you require, see the APRS web pages for details. The example FILTER is for 25km radius of Sutton Bank in the UK and is used for illustration only.
3. The socket is by default configured as a Blocking Read, hence on each read it blocks, (ie waits and the program is suspended) approximately 20s until the OGN Beacon sends a response. This is the case if no data traffic is being broadcast by the Beacon otherwise reads will be satisfied any time the beacon sends data.
4. libfap.py is used to parse the data lines returned from the OGN Beacon, the example code illustrates how to do this but does nothing with the result. Note that a line returned by the Beacon may not have fields which libfap.py parses in which case these can be returned as pointers which if referenced raise ValueError Exceptions; these need to be handled appropriately.
5. The 'keepalive' to keep the socket open are the lines "rtn = sock\_file.write("#Python Example App\n\n"); sock\_file.flush()". If flush() is not called the 'writes' are buffered and not sent, the result being the Beacon will start returning zero length lines after approx 30 minutes of being opened. The text on the write is arbitary except it must start with '#' and end with newline '\n'.

## Acknowledgements

This example is based on that provided in github by Tom Hayward (kd7lxl). I would like to thank Tom for providing libfap.py and the original example.  
For additional details on libfap.py go to github.

## Python code example

```
#
# Python code to show access to OGN Beacons
# 
 
#-------------------- Corrected libfap.py Start------------------
from ctypes import *
from datetime import datetime
import socket
import time
 
try:
    # Try loading linux library
#    libfap = cdll.LoadLibrary('libfap.so')
    libfap = cdll.LoadLibrary('libfap.so.6')
except OSError:
    try:
        # Try loading Mac OS X library
        libfap = cdll.LoadLibrary('libfap.dylib')
    except OSError:
        try:
            # This might find the dll for Windows, but it has not been tested
            libfap = cdll.LoadLibrary('libfap')
        except OSError:
            raise OSError, 'Could not find libfap.'
time_t = c_long
fap_error_code_t = c_int
(
    fapPACKET_NO,
    fapPACKET_SHORT,
    fapPACKET_NOBODY,
    fapSRCCALL_NOAX25,
    fapSRCCALL_BADCHARS,
    fapDSTPATH_TOOMANY,
    fapDSTCALL_NONE,
    fapDSTCALL_NOAX25,
    fapDIGICALL_NOAX25,
    fapDIGICALL_BADCHARS,
    fapTIMESTAMP_INV_LOC,
    fapTIMESTAMP_INV_OBJ,
    fapTIMESTAMP_INV_STA,
    fapTIMESTAMP_INV_GPGGA,
    fapTIMESTAMP_INV_GPGLL,
    fapPACKET_INVALID,
    fapNMEA_INV_CVAL,
    fapNMEA_LARGE_EW,
    fapNMEA_LARGE_NS,
    fapNMEA_INV_SIGN,
    fapNMEA_INV_CKSUM,
    fapGPRMC_FEWFIELDS,
    fapGPRMC_NOFIX,
    fapGPRMC_INV_TIME,
    fapGPRMC_INV_DATE,
    fapGPRMC_DATE_OUT,
    fapGPGGA_FEWFIELDS,
    fapGPGGA_NOFIX,
    fapGPGLL_FEWFIELDS,
    fapGPGLL_NOFIX,
    fapNMEA_UNSUPP,
    fapOBJ_SHORT,
    fapOBJ_INV,
    fapOBJ_DEC_ERR,
    fapITEM_SHORT,
    fapITEM_INV,
    fapITEM_DEC_ERR,
    fapLOC_SHORT,
    fapLOC_INV,
    fapLOC_LARGE,
    fapLOC_AMB_INV,
    fapMICE_SHORT,
    fapMICE_INV,
    fapMICE_INV_INFO,
    fapMICE_AMB_LARGE,
    fapMICE_AMB_INV,
    fapMICE_AMB_ODD,
    fapCOMP_INV,
    fapMSG_INV,
    fapWX_UNSUPP,
    fapUSER_UNSUPP,
    fapDX_INV_SRC,
    fapDX_INF_FREQ,
    fapDX_NO_DX,
    fapTLM_INV,
    fapTLM_LARGE,
    fapTLM_UNSUPP,
    fapEXP_UNSUPP,
    fapSYM_INV_TABLE,
    fapNOT_IMPLEMENTED,
    fapNMEA_NOFIELDS,
    fapNO_APRS
) = map(c_int, xrange(62))
# fap_packet_type_t
(
    fapLOCATION,
    fapOBJECT,
    fapITEM,
    fapMICE,
    fapNMEA,
    fapWX,
    fapMESSAGE,
    fapCAPABILITIES,
    fapSTATUS,
    fapTELEMETRY,
    fapTELEMETRY_MESSAGE,
    fapDX_SPOT,
    fapEXPERIMENTAL
) = map(c_int, xrange(13))
 
(
    fapPOS_COMPRESSED,
    fapPOS_UNCOMPRESSED,
    fapPOS_MICE,
    fapPOS_NMEA
) = map(c_int, xrange(4))
class fap_wx_report_t(Structure):
    _fields_ = [
        ('wind_gust', POINTER(c_double)),
        ('wind_dir', POINTER(c_uint)),
        ('wind_speed', POINTER(c_double)),
        ('temp', POINTER(c_double)),
        ('temp_in', POINTER(c_double)),
        ('rain_1h', POINTER(c_double)),
        ('rain_24h', POINTER(c_double)),
        ('rain_midnight', POINTER(c_double)),
        ('humidity', POINTER(c_uint)),
        ('humidity_in', POINTER(c_uint)),
        ('pressure', POINTER(c_double)),
        ('luminosity', POINTER(c_uint)),
        ('snow_24h', POINTER(c_double)),
        ('soft', c_char_p),
    ]
class fap_telemetry_t(Structure):
    _fields_ = [
        ('seq', c_uint),
        ('val1', c_double),
        ('val2', c_double),
        ('val3', c_double),
        ('val4', c_double),
        ('val5', c_double),
        ('bits', c_byte * 8),
    ]
class fap_packet_t(Structure):
    _fields_ = [
        ('error_code', POINTER(fap_error_code_t)), # POINTER(fap_error_code_t)
#        ('error_message', c_char_p),
        ('type', POINTER(c_int)), # POINTER(fap_packet_type_t)
        ('orig_packet', c_char_p),
        ('orig_packet_len', c_uint),
        ('header', c_char_p),
        ('body', c_char_p),
        ('body_len', c_uint),
        ('src_callsign', c_char_p),
        ('dst_callsign', c_char_p),
        ('path', POINTER(c_char_p)),
        ('path_len', c_uint),
        ('latitude', POINTER(c_double)),
        ('longitude', POINTER(c_double)),
        ('format', POINTER(c_int)), # POINTER(fap_pos_format_t)
        ('pos_resolution', POINTER(c_double)),
        ('pos_ambiguity', POINTER(c_uint)),
        ('dao_datum_byte', c_byte),
        ('altitude', POINTER(c_double)),
        ('course', POINTER(c_uint)),
        ('speed', POINTER(c_double)),
        ('symbol_table', c_byte),
        ('symbol_code', c_byte),
        ('messaging', POINTER(c_short)),
        ('destination', c_char_p),
        ('message',c_char_p ),
        ('message_ack', c_char_p),
        ('message_nack', c_char_p),
        ('message_id', c_char_p),
        ('comment', c_char_p),
        ('comment_len', c_uint),
        ('object_or_item_name', c_char_p),
        ('alive', POINTER(c_short)),
        ('gps_fix_status', POINTER(c_short)),
        ('radio_range', POINTER(c_uint)),
        ('phg', c_char_p),
        ('timestamp', POINTER(time_t)),
        ('raw_timestamp', c_char_p),            # Added
        ('nmea_checksum_ok', POINTER(c_short)),
        ('wx_report', POINTER(fap_wx_report_t)),
        ('telemetry', POINTER(fap_telemetry_t)),
        ('messagebits', c_char_p),
        ('status', c_char_p),
        ('status_len', c_uint),
        ('capabilities', POINTER(c_char_p)),
        ('capabilities_len', c_uint),
    ]
def get_timestamp(self):
    return datetime.fromtimestamp(self.timestamp[0])
 
def __repr__(self):
    return '%s(\'%s:%s\')' % (self.__class__.__name__, self.header, self.body)
 
libfap.fap_parseaprs.restype = POINTER(fap_packet_t)
libfap.fap_explain_error.argtypes = [fap_error_code_t]
libfap.fap_explain_error.restype = c_char_p
libfap.fap_mice_mbits_to_message.argtypes = [c_char_p]
libfap.fap_mice_mbits_to_message.restype = c_char_p
libfap.fap_distance.argtypes = [c_double, c_double, c_double, c_double]
libfap.fap_distance.restype = c_double
libfap.fap_direction.argtypes = [c_double, c_double, c_double, c_double]
libfap.fap_direction.restype = c_double
libfap.fap_count_digihops.argtypes = [POINTER(fap_packet_t)]
libfap.fap_count_digihops.restype = c_int
libfap.fap_check_ax25_call.argtypes = [c_char_p, c_short]
libfap.fap_check_ax25_call.restype = c_char_p
libfap.fap_kiss_to_tnc2.argtypes = [c_char_p, c_uint, c_char_p, c_uint, POINTER(c_uint)]
libfap.fap_kiss_to_tnc2.restype = c_int
libfap.fap_tnc2_to_kiss.argtypes = [c_char_p, c_uint, c_uint, c_char_p, c_uint]
libfap.fap_tnc2_to_kiss.restype = c_int
libfap.fap_ax25_to_tnc2.argtypes = [c_char_p, c_uint, c_char_p, c_uint]
libfap.fap_ax25_to_tnc2.restype = c_int
libfap.fap_tnc2_to_ax25.argtypes = [c_char_p, c_uint, c_char_p, c_uint]
libfap.fap_tnc2_to_ax25.restype = c_int
libfap.fap_free.argtypes = [POINTER(fap_packet_t)]
 
#---------------------- Corrected libfap.py End----------------
 
#----------------------ogn_main.py start-----------------------
 
print "Start Python_Test"
# create socket & connect to server
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(('aprs.glidernet.org', 14580))
print "Socket sock connected"
 
# logon to OGN APRS network    
USER = "PythonEx"               # Set to your username for sending data
PASSCODE = -1                   # Passcode = -1 is readonly, set to your passcode for useranme to send data
FILTER_DETAILS = "filter r/+54.2288/-1.2096/25\n "
login = 'user %s pass %s vers Python_Example 0.0.1 %s'  % (USER, PASSCODE , FILTER_DETAILS)
sock.send(login)    
 
# Make the connection to the server
sock_file = sock.makefile()
 
# Initialise libfap.py for parsing returned lines
print "libfap_init"
libfap.fap_init()
 
keepalive_count = 1
keepalive_time = time.time()
start_time = time.time()
for i in range(1000000):           
    #Loop for a long time with a count, illustrative only
    current_time = time.time()
    elapsed_time = current_time - keepalive_time
    if (current_time - keepalive_time) > 600:        # keepalives every 10mins
        try:
            rtn = sock_file.write("#Python Example App\n\n")
            # Make sure keepalive gets sent. If not flushed then buffered
            sock_file.flush()  
            run_time = time.time() - start_time   
            print "Send keepalive no: ", keepalive_count, " After elapsed_time: ", int((current_time - keepalive_time)), " After runtime: ", int(run_time), " secs"
            keepalive_time = current_time
            keepalive_count = keepalive_count + 1
        except Exception, e:
            print ('something\'s wrong with socket write. Exception type is %s' % (`e`))
 
    print "In main loop. Count= ", i
    try:
        # Read packet string from socket
        packet_str = sock_file.readline()
        print "packet string length is: ", len(packet_str), " packet is: ", packet_str
    except socket.error:
        print "Socket error on readline"
        continue      
 
    # Parse packet using libfap.py into fields to process, eg:
    packet = libfap.fap_parseaprs(packet_str, len(packet_str), 0) 
    print 'Callsign is: %s' % (packet[0].src_callsign) 
    print 'Packet body returned is: %s\n' % (packet[0].body)
 
    # A zero length line should not be return if keepalives are being sent
    # A zero length line will only be returned after ~30m if keepalives are not sent
    if len(packet_str) == 0:
        print "Read returns zero length string. Failure.  Orderly closeout"
        break
 
# Close libfap.py to avoid memory leak
libfap.fap_cleanup()
 
# close socket -- must be closed to avoid buffer overflow
sock.shutdown(0)
sock.close()
print "Python Test Exit"
```

# OGN to SilentWings interface

[SWiface](https://github.com/glidernet/SWiface) OGN to Silent Wings Studio interface (Python)


## Subscribing to OGN data using Ruby

## Gems for OGN flavoured APRS

- [ogn\_client-ruby](https://rubygems.org/gems/ogn_client-ruby)
  - [GitHub](https://github.com/svoop/ogn_client-ruby)
  - [Wiki](https://github.com/svoop/ogn_client-ruby/wiki)

## Gems for APRS

- [aprs-is](https://rubygems.org/gems/aprs-is)
- [aprs\_parser](https://rubygems.org/gems/aprs_parser)


## Ogn Client

## **[GIT repository](https://github.com/wbuczak/ogn-client-java)**

*depends-on: ogn-commons*

For detailed API description, please look into the [JavaDoc](http://glidernet.github.io/ogn-client-java)

#### Main classes and interfaces

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | class or interface | description | additional info | | --- | --- | --- | | [AircraftBeaconListener](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/AircraftBeaconListener.java) |  |  | | [ReceiverBeaconListener](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/ReceiverBeaconListener.java) |  |  | | [OgnClient](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/OgnClient.java) |  | When connecting, you can pass [APRS filter](http://www.aprs-is.net/javAPRSFilter.aspx) as an argument to Client's connect() method. | | [OgnClientFactory](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/OgnClientFactory.java) | To be used to create OGN client instances | can be used with or without AircraftDescriptorProviders (see 2 examples below) | |

#### Demo client programs

##### Subscribing to aircraft beacons

###### Simplest subscription

The example below shows how to use OGN client to subscribe to AircraftBeacons. No aircraft descriptor providers are used, therefore the client will receive bear beacons, with no static information describing an aircraft.

[OgnDemoAircraftBeaconsClient](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/demo/OgnDemoAircraftBeaconsClient.java)  
[Program Output](/developers/clients/)

###### Using descriptor providers

In most cases, you want to know what is the aircraft you get a positioning update for. You can configure OGN client to use so-called AircraftDescriptorProviders which will be resolving this information for you automatically. OGN commons library includes FileDbDescriptorProvider which can be used together with FlarmNetDb or OgnDb. The OGN database is the default source of the aircraft descriptive information, however if needed, you are free to implement your own, custom providers.

The example below demonstrates how to use OGN client to subscribe to AircraftBeacons, using aircraft descriptor providers to resolve static information describing aircraft.

Please note that one can register more than one aircraft descriptor providers at a time. In such case they will be queried in the order of declaration, until a successful descriptor is found, or none.

[OgnDemoAircraftBeaconsClient2](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/demo/OgnDemoAircraftBeaconsClient2.java)  
[Program Output](/developers/clients/)

###### Creating multiple client instances

Sometimes you may need to create several instances of OGN client (e.g. you may want them to subscribe with different filters or to different servers, on different ports etc..)  
[OgnDemoAircraftBeaconsClient3](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/demo/OgnDemoAircraftBeaconsClient3.java) demonstrates how to do it.

##### Subscribing to receiver beacons

The example below demonstrates how to use OGN client to subscribe to ReceiverBeacons.

[OgnDemoReceiverBeaconsClient](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/demo/OgnDemoReceiverBeaconsClient.java)  
[Program Output](/developers/clients/)


## Subscribing to OGN data using C++

Cpp-lib has an APRS/OGN and DDB parser.

<https://github.com/gewesp/cpp-lib>

[This](https://github.com/gewesp/cpp-lib/blob/master/testing/ogn-minimal.cpp) is a minimal client example complete with APRS and DDB parsing.

```
//
// Minimal OGN client example
//

#include <exception>
#include <iostream>
#include <stdexcept>
#include <string>

#include <cassert>

#include "cpp-lib/sys/network.h"
#include "cpp-lib/ogn.h"

using namespace cpl::util::network;
using namespace cpl::ogn;

void process(aprs_parser& parser, std::istream& is, std::ostream& os) {
  std::string line;

  aircraft_rx_info_and_name acft;
  station_info_and_name     stat;

  while (std::getline(is, line)) {
    if (line.empty() || '#' == line[0]) { continue; }

    if (parser.parse_aprs_aircraft(line, acft)) {
      os << acft.first << ' ' << acft.second << std::endl;
    } else if (parse_aprs_station(line, stat)) {
      os << stat.first << ' ' << stat.second << std::endl;
    } else {
      os << "parse error: " << line << std::endl;
    }
  }
}

int main() {
  try {
    // Instantiate parser, query DDB once per hour
    aprs_parser parser(std::cerr, 3600);

    // Connect to OGN and log in
    auto c = connect(std::cerr);
    instream is(*c);
    onstream os(*c);

    login(std::clog, os, is, "test-client v1.00");

    // Process data stream, write to stdout
    process(parser, is, std::cout);
  } catch (std::exception const& e) {
    std::cerr << "error: " << e.what() << std::endl;
    return 1;
  }
}
```


## Subscribing to OGN data using Java

# Subscribing to OGN data

A simple Java API is available allowing to subscribe to the OGN beacons (aircraft positioning updates as well as base stations beacons).  
The source code is available on GitHub and can easily be built with [Apache Maven](http://maven.apache.org).

# Projects

## libraries

### [ogn-commons](/developers/clients/)

This project provides classes and interfaces describing aircraft and receiver beacons (OgnBeacon and its specializations: AircraftBeacon & ReceiverBeacon), classes implementing parsing mechanisms for OGN APRS sentences, utility classes for serialization and deserialization of OGN beacons to and from JSON, aircraft descriptors, handling FlarmNet database, etc.  
This module is to be shared across other java modules or applications and should be easily compilable on different platforms (including Android), therefore it is kept simple, with absolute minimum 3rd party dependencies needed.

### [ogn-client](/developers/clients/)

This project provides classes and interfaces allowing subscription to OGN beacons. It provides factory for creating OGN client objects, handling subscriptions, defines beacon listeners, etc..  
This library can be used by any Java application which needs to subscribe to OGN data.

## applications

### [ogn-gateway-java](/developers/clients/)

The gateway is a standalone application and its main purpose is logging traffic passing through the OGN infrastructure and relaying OGN beacons to different systems (namely live.glidernet.org, FR24,…) in expected format and using expected protocol. In addition some computing plugins are implemented (e.g. the "stats" plugin), which process information extracted from the beacons (aircraft and receiver).  
The so-called "forwarders" are implemented as plugins and once deployed to the expected plugin folder are automatically registered and start working. No need to restart ogn-gateway for that! OGN gateway also logs all packets into IGC files (can be enabled/disabled).

### [ogn-gateway-web](/developers/clients/)

The gateway-web is a standalone spring boot application and its main purpose is serving data acquired into ogn statistics database (through ogn-gatway with statistics plugin) via HTTP.

# howto build

To build modules, you will need JDK 8+ and [Maven](http://maven.apache.org/) to be installed in your system. This is not the place to introduce Maven in details, most Java developers are familiar with the tool anyway. If you are developing under Eclipse, it will be convenient for you to install [m2e](https://www.eclipse.org/m2e) plugin.

Please mind the dependency between the modules. If you are building from command line, you must build the modules in the following order:

```
cd ogn-commons-java
mvn install

cd ..
cd ogn-client-java
mvn install
```

```
cd ogn-gateway-java
mvn package
```

## quick maven installation under ubuntu

Follow this [simple procedure](http://examples.javacodegeeks.com/enterprise-java/maven/how-to-install-maven-on-ubuntu)


## Ogndemoreceiverbeaconsclient Output

```
{
  "id" : "EPLU",
  "timestamp" : 1417800509000,
  "lat" : 51.42766666666667,
  "lon" : 16.19416666666667,
  "alt" : 154.8,
  "rawPacket" : "EPLU>APRS,TCPIP*,qAC,GLIDERN2:/172829h5125.66NI01611.65E&/A=000508 v0.1.4 CPU:0.0 RAM:153.3/1054.7MB NTP:1.8ms/-7.5ppm RF:+45+2.1ppm/-0.09dB",
  "version" : "0.1.4",
  "cpuLoad" : 0.0,
  "cpuTemp" : "NaN",
  "totalRam" : 1054.7,
  "freeRam" : 153.3,
  "ntpError" : 1.8,
  "rtCrystalCorrection" : -7.5,
  "recCrystalCorrection" : 45,
  "recCrystalCorrectionFine" : 2.1,
  "recInputNoise" : -0.09,
  "numericVersion" : 1004,
  "recAbsCorrection" : 47.1,
  "serverName" : "GLIDERN2"
}
{
  "id" : "LFLE",
  "timestamp" : 1417800512000,
  "lat" : 45.557333333333325,
  "lon" : 5.976500000000001,
  "alt" : 297.8,
  "rawPacket" : "LFLE>APRS,TCPIP*,qAC,GLIDERN2:/172832h4533.44NI00558.59E&/A=000977 v0.1.4 CPU:0.3 RAM:253.6/517.6MB NTP:0.5ms/-30.2ppm RF:+50-0.6ppm/+2.87dB",
  "version" : "0.1.4",
  "cpuLoad" : 0.3,
  "cpuTemp" : "NaN",
  "totalRam" : 517.6,
  "freeRam" : 253.6,
  "ntpError" : 0.5,
  "rtCrystalCorrection" : -30.2,
  "recCrystalCorrection" : 50,
  "recCrystalCorrectionFine" : -0.6,
  "recInputNoise" : 2.87,
  "numericVersion" : 1004,
  "recAbsCorrection" : 49.4,
  "serverName" : "GLIDERN2"
}
...
...
```


## ogn-gateway-java

# Introduction

**[GIT repository](https://github.com/wbuczak/ogn-gateway-java)**

*depends-on: ogn-commons, ogn-client*

OGN gateway is a java application which subscribes to OGN data (AircraftBeacons and ReceiverBeacons) and:

- decodes received OGN APRS messages and logs aircraft beacons into IGC files ( unless IGC logging is disabled )
- relays received and decoded beacons to ogn-gateway plugins for further processing. (See [list of available plugins](#available_ogn_gateway_plugins) below)

![ogn-gateway-pure-aprs-standalone.png](/images/wiki/dev-java-ogn-gateway-java/ogn-gateway-pure-aprs-standalone.png)

# Running the gateway in docker

![docker.png](/images/wiki/dev-java-ogn-gateway-java/docker.png) greatly simplifies startup of the application. Images are available on Docker Hub repository. That's the easiest and fastest way of launching the gateway. You can run it on your machine (or in a cloud!) and you don't need to checkout the code, compile, configure, etc.. anymore.

[See available docker images](https://hub.docker.com/search/?isAutomated=0&isOfficial=0&page=1&pullCount=0&q=ogndocker)

Of course if you still prefer to do it the "classic" way (i.e. checkout sources, build & run the app…) follow [this tutorial](/developers/clients/).

# The OGN gateway plugins

A plugin receives notifications on its interface ( respectively AircraftBeacon or ReceiverBeacons ) and can do with it whatever it needs ( forward, compute some information etc.)

## Available plugins

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | plugin name | current version | description | requirements | | --- | --- | --- | --- | | [ogn-gateway-live](https://github.com/wbuczak/ogn-gateway-live) | 1.0.0 | a plugin forwarding AircraftBeacons to [live.glidernet.org](http://live.glidernet.org) through HTTP POST | live.glidernet.org requires authentication. Therefore the plugin needs live.glidernet.org.passwd property to be set (it can be put into ogn-gateway's property file (conf/gateway.properties) (prefered method!) or it can be set as a JVM env. variable at the gateway's startup (-Dlive.glidernet.org.passwd=…) Unless set a default value ( anonymous ) will be used | | [ogn-gateway-fr24](https://github.com/wbuczak/ogn-gateway-fr24) | 1.0.0 | a plugin forwarding AircraftBeacons to [FlightRadar24](http://flightradar24.com/) |  | | ogn-gateway-sbb | *1.0.0 under development* | a plugin starting an SBB server which forwards AircraftBeacons to connected clients according to SBS/Basestation TCP/30003 [protocol](http://homepages.mcb.net/bones/SBS/Article/Barebones42_Socket_Data.htm) |  | | [ogn-gateway-stats](https://github.com/wbuczak/ogn-gateway-stats) | 1.0.0 | This plugin is responsible for the analysis, computing and storing of selected information extracted from aircraft and receiver beacons in a SQLite database. These information include: number of aircraft beacons received by each individual OGN station (daily), max. range captured by each of the receivers (daily), max. altitudes captured by each of the receivers (daily), etc.. |  | | [ogn-gateway-amqp](https://github.com/wbuczak/ogn-gateway-amqp) | 1.0.0 | This plugin relays OGN beacons to AMQP (RabbitMQ) broker |  | | [ogn-gateway-asterix](https://github.com/wbuczak/ogn-gateway-asterix) | *0.0.1 under development* | This plugin sends (UDP multicast) OGN beacons converted to [Asterix CAT21](https://www.eurocontrol.int/sites/default/files/content/documents/nm/asterix/archives/asterix-cat021-asterix-ads-b-messages-part-12-v1.4-072009.pdf) . [This ogn-gateway configuration](/developers/clients/) is proposed for ATC |  | | [ogn-gateway-udp](https://github.com/wbuczak/ogn-gateway-udp) | 0.0.1 | This plugin multicasts (UDP multicast) OGN beacons converted to JSON |  | |

## Implementing new plugin

Implementing a new ogn plugin is generally quite easy (well..it depends of course what the new plugin will be doing;-) ) and in practice one does not need to be aware at all of the whole ogn-gateway internals!. OGN gateway plugin is a standalone project which should produce a jar archive just compliant with the two following rules:

1. at least one of its classes must implement the [OgnAircraftBeaconForwarder](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/forwarder/OgnAircraftBeaconForwarder.java) interface
2. the JAR must contain META-INF/services/org.ogn.commons.beacon.forwarder.OgnAircraftBeaconForwarder text file with a list of fully qualified names of the classes implementing the mentioned interface, e.g:

```
# this class implements OGN forwarder for FlighRadar24
org.ogn.gateway.fr24.FR24Forwarder
```

For a reference have a look into the code of any existing plugins from the [list](#available_ogn_gateway_plugins)

## Deploying a new plugin

Once build, your new plugin jar simply needs to be put into ogn-gateway's configured plugin folder. It will be automatically discovered and initialized. No need to restart the gateway.

# Log files description

Once started, the OGN gateway will be producing a number of logs. I shortly describe the default set below. Please note that the number of logs and their thresholds can easily be reconfigured (also at runtime) by manipulating the **log4j.xml** configuration file which can be found in the conf subfolder.

**log** folder contains the following log files:

- ogn-gateway.log

Gateway-specific runtime information. Normally you should not see much in that log (since its default treshold is INFO). In case of normal operation there will be information in which mode the gateway has been started (simulation or not), which plugins have been loaded etc. By default this log uses rolling appender (it creates log files of max 10Mb and max. 2 backups) It can of course be tuned (conf/log4j.xml)

example:

```
2015-01-13 17:33:47.950 INFO  org.ogn.gateway.OgnGateway  - starting OGN gateway process
2015-01-13 17:33:49.349 INFO  org.ogn.commons.igc.IgcLogger  - creating igc logger [log-folder: log/igc, mode: ASYNC]
2015-01-13 17:33:49.418 INFO  org.ogn.gateway.OgnGateway  - simulation mode: true
2015-01-13 17:37:19.287 INFO  org.ogn.gateway.PluginsManager  - registering plug-in org.ogn.gateway.live.LiveGlidernetForwarder live.glidernet.org forwarder 1.0.0 relays OGN aircraft beacons to live.glidernet.org
2015-01-13 17:37:49.287 INFO  org.ogn.gateway.PluginsManager  - registering plug-in org.ogn.gateway.fr24.FR24Forwarder FR24 forwarder 0.0.1 relays OGN aircraft beacons to FlightRadar24 system
```

- ogn-client.log

All the output produced by the ogn-client-java module ends up in this file. By default not much noise is expected (the default logging threshold for that logger is INFO, yet like in case of any other loggers it can be changed at any time if needed). By default it uses rolling appender with max. 5Mb file size and 2 backups (see conf/log4j.xml for details)

- forwarded.log

This logger logs ALL the packets which are in theory supposed to be relayed to the ogn gateway plugins. In theory - because if a gateway works in simulation mode an entry will still be logged yet a beacon is in fact not relayed.  
This logger uses daily-rolling appender - i.e. one file per day is created.

columns: timestamp, stealth-flag, ogn-is-tracked-flag, address-type, num-of-error-bits, plugin-name, plugin-version, aprs-raw-packet  
example:

```
2015-03-30 18:02:15.951 false false FLARM 0 FR24 forwarder 1.0.0 FLRDD88EB>APRS,qAS,LOWG:/160213h4659.79N/01525.92E'/A=001115 id06DD88EB +020fpm +0.0rot 11.8dB 0e -3.8kHz
2015-03-30 18:02:31.001 false false FLARM 0 live.glidernet.org forwarder 1.0.0 FLRDD88EB>APRS,qAS,LOWG:/160228h4659.79N/01525.92E'/A=001112 id06DD88EB +020fpm +0.0rot 9.2dB 0e -4.0kHz
2015-03-30 18:02:33.029 false false ICAO 0 FR24 forwarder 1.0.0 ICA4B521A>APRS,qAS,LFNC:/160229h4439.73N/00641.36E'037/070/A=008830 id054B521A +119fpm +0.1rot 11.0dB 0e -0.3kHz gps3x4
2015-03-30 18:02:33.029 false false ICAO 0 live.glidernet.org forwarder 1.0.0 ICA4B521A>APRS,qAS,LFNC:/160229h4439.73N/00641.36E'037/070/A=008830 id054B521A +119fpm +0.1rot 11.0dB 0e -0.3kHz gps3x4
```

- discarded.log

This logger logs ALL the packets which are discarded by the gateway (i.e. NOT relayed to the forwarder plugins) due to several reasons (e.g. the number of error bits exceeds the max. accepted etc..)  
This logger uses daily-rolling appender - i.e. one file per day is created.

columns: timestamp, stealth-flag, is-tracked-flag, address-type, num-of-error-bits, raw-aprs-packet  
example:

```
2015-03-30 17:14:07.916 false false ICAO 6 WK518>APRS,qAS,UKKIR:/151357h5310.15N\00011.83W^258/054/A=000623 id2143C38E +535fpm -1.0rot 4.8dB 6e -5.4kHz gps2x2
2015-03-30 17:14:50.961 false false ICAO 11 WK518>APRS,qAS,UKKIR:/151445h5309.90N\00013.11W^253/060/A=000574 id2143C38E -237fpm +0.1rot 4.5dB 11e -5.5kHz gps1x2
2015-03-30 17:20:29.825 false false ICAO 9 WK518>APRS,qAS,UKKIR:/152015h5309.63N\00012.12W^165/093/A=000531 id2143C38E -514fpm -0.2rot 5.0dB 9e -6.0kHz gps2x2
2015-03-30 17:32:25.867 false false ICAO 7 TE311>APRS,qAS,UKLSW:/153222h5303.49N\00010.43W^052/190/A=002024 id2143C396 -2533fpm -0.6rot 5.8dB 7e -7.7kHz gps2x1 hearC78E
```

- out.log

All stdout/err not caught by any other loggers would end up in this file. Useful to look into for debugging in case of problems.

- procstate.log

Logs an entry each time ogn-gateway process is started or stopped.

columns: timestamp, host-name, operation, status  
example:

```
2015-01-13 17:33:46.924 ognhost.org       START   OK
```

**log/aprs** subfolder:

- aircraft-raw.log

No need to describe I hope. It uses a daily-rolling appender.

columns: timestamp, raw-aprs-packet  
example:

```
2015-01-14 17:37:17.734 FLRDDDF2F>APRS,qAS,LFNF:/162201h4344.23N/00548.13E'180/065/A=001453 id06DDDF2F -989fpm +0.3rot 14.8dB 0e +17.5kHz gps3x4
2015-01-14 17:37:18.837 FLRDD88EB>APRS,qAS,LOWG:/163715h4659.79N/01525.92E'/A=001125 id06DD88EB +000fpm +0.0rot 8.0dB 0e -6.3kHz
```

- aircraft-decoded.log

No need to describe I hope. It uses a daily-rolling appender.

example:

```
2015-01-14 17:36:36.717 D-6346 {
  "id" : "D-6346",
  "timestamp" : 1421253393000,
  "lat" : 52.91683333333334,
  "lon" : 8.823333333333332,
  "alt" : 36.9,
  "rawPacket" : "D-6346>APRS,qAS,Sykeihgr:/163633h5255.01N/00849.40E'/A=000121 id06DDACFC -019fpm +0.0rot 32.8dB 0e -3.2kHz gps2x3",
  "receiverName" : "Sykeihgr",
  "track" : 0,
  "groundSpeed" : 0.0,
  "address" : "DDACFC",
  "addressType" : "FLARM",
  "aircraftType" : "GLIDER",
  "stealth" : false,
  "climbRate" : -0.1,
  "turnRate" : 0.0,
  "signalStrength" : 32.8,
  "frequencyOffset" : -3.2,
  "gpsStatus" : "2x3",
  "errorCount" : 0,
  "heardAircraftIds" : [ ]
} {
  "regNumber" : "D-6346",
  "cn" : "46",
  "owner" : "SFV Hoya",
  "homeBase" : "HOYA",
  "model" : "Ka-8",
  "freq" : "122.475"
}
```

- receivers-raw.log

No need to describe I hope. It uses a daily-rolling appender.

columns: timestamp, raw-aprs-packet  
example:

```
2015-01-14 17:38:49.107 NewburyS>APRS,TCPIP*,qAC,GLIDERN1:/163848h5120.77NI00120.35W&/A=000518 CPU:3.7 RAM:166.8/458.7MB NTP:0.9ms/-19.4ppm +47.6C RF:+74-6.5ppm/-0.8dB
2015-01-14 17:38:49.179 Bueron>APRS,TCPIP*,qAC,GLIDERN2:/163848h4712.83NI00805.89E&/A=001830 CPU:0.9 RAM:121.3/458.7MB NTP:2.1ms/-40.1ppm +57.3C RF:+29+0.6ppm/+4.9dB
```

- receivers-decoded.log

No need to describe I hope. It uses a daily-rolling appender.

```
2015-01-14 17:39:35.294 Sylwek {
  "id" : "Sylwek",
  "timestamp" : 1421253574000,
  "lat" : 50.0325,
  "lon" : 19.9425,
  "alt" : 229.8,
  "rawPacket" : "Sylwek>APRS,TCPIP*,qAC,GLIDERN2:/163934h5001.95NI01956.55E&/A=000754 v0.1.4 CPU:0.5 RAM:767.7/1016.9MB NTP:0.3ms/+2.5ppm RF:+62-1.3ppm/+0.96dB",
  "version" : "0.1.4",
  "cpuLoad" : 0.5,
  "cpuTemp" : "NaN",
  "totalRam" : 1016.9,
  "freeRam" : 767.7,
  "ntpError" : 0.3,
  "rtCrystalCorrection" : 2.5,
  "recCrystalCorrection" : 62,
  "recCrystalCorrectionFine" : -1.3,
  "recInputNoise" : 0.96,
  "serverName" : "GLIDERN2",
  "recAbsCorrection" : 60.7,
  "numericVersion" : 1004
}
```

- unmached.log

If an OGN aprs packet contains fields which have unexpected format such packets will be logged into this log. This logger uses daily-rolling appender.

example (MotServlx has probably DVB-T dongle issue - and does not send RF information in the expected format - crystal correlation is missing):

```
2015-01-14 16:52:40.057 AprsReceiverBeacon - aprs-sentence:[MotServlx>APRS,TCPIP*,qAC,GLIDERN1:/155239h4535.55NI00551.73E&/A=001007 v0.1.4 CPU:0.0 RAM:104.7/867.3MB NTP:0.5ms/-2.6ppm RF:+60+0.0ppm] unmatched aprs parms: [RF:+60+0.0ppm]
2015-01-14 16:57:40.153 AprsReceiverBeacon - aprs-sentence:[MotServlx>APRS,TCPIP*,qAC,GLIDERN1:/155739h4535.55NI00551.73E&/A=001007 v0.1.4 CPU:0.0 RAM:104.7/867.3MB NTP:0.5ms/-2.6ppm RF:+60+0.0ppm] unmatched aprs parms: [RF:+60+0.0ppm]
2015-01-14 17:02:40.343 AprsReceiverBeacon - aprs-sentence:[MotServlx>APRS,TCPIP*,qAC,GLIDERN1:/160239h4535.55NI00551.73E&/A=001007 v0.1.4 CPU:0.0 RAM:104.2/867.3MB NTP:0.5ms/-2.6ppm RF:+60+0.0ppm] unmatched aprs parms: [RF:+60+0.0ppm]
2015-01-14 17:07:40.200 AprsReceiverBeacon - aprs-sentence:[MotServlx>APRS,TCPIP*,qAC,GLIDERN1:/160739h4535.55NI00551.73E&/A=001007 v0.1.4 CPU:0.0 RAM:104.2/867.3MB NTP:0.5ms/-2.6ppm RF:+60+0.0ppm] unmatched aprs parms: [RF:+60+0.0ppm]
2015-01-14 17:12:40.124 AprsReceiverBeacon - aprs-sentence:[MotServlx>APRS,TCPIP*,qAC,GLIDERN1:/161239h4535.55NI00551.73E&/A=001007 v0.1.4 CPU:0.0 RAM:104.0/867.3MB NTP:0.5ms/-2.6ppm RF:+60+0.0ppm] unmatched aprs parms: [RF:+60+0.0ppm]
```

**log/igc** subfolder:  
OGN logs [IGC](http://vali.fai-civl.org) files using [IGC logger](/developers/clients/#other-classes).  
Note: The default location of IGC files can be changed by overwriting a ogn.gateway.igc.folder property ( in the gateway.properties file, setting corresponding JVM env. variable: -Dogn.gateway.igc.folder=…) or by setting OGN\_GATEWAY\_IGC\_FOLDER environment variable.

example:

```
[ognuser@ognhost 2015-01-14]$ pwd
/home/ognuser/ogn/ogn-gateway/log/igc/2015-01-14
[ognuser@ognhost 2015-01-14]$ ls -1
2015-01-14_D-6346.IGC
2015-01-14_D-KDSD.IGC
2015-01-14_D-KTCJ.IGC
2015-01-14_D-KTIO.IGC
2015-01-14_F-BNSQ.IGC
2015-01-14_F-CEAV.IGC
2015-01-14_F-CECN.IGC
...
...
```

The logging thresholds of ALL logs can be changed at runtime by modifying the log4j.xml configuration (which can be found in the /conf subfolder). The file is monitored and the new configuration will be taken into account usually in 30sec (of course that can also be configured as a property in the gateway.properties or passed as a JVM env. variable)

# Introspecting the gateway process (JMX)

JMX is very handy to introspect a running java process. JMX beans expose a variety of metrics which can be monitored at run-time and help to detect problems (e.g. memory leaks, growing number of threads, deadlocks etc..). There is a set of beans exposed by default by every java process but in addition ogn-gateway-java exports a set of its own "specific" beans.

Once the ogn-gateway-java process is up and running on its deployment machine, launch the jconsole from cmd line (note: jconsole is a part of JDK, so again it is assumed JDK is correctly configured on the machine from which you are about to connect):

```
jconsole
```

and in order to connect remotely to the ogn-gateway-java process, type the host, port, user-name (you can log in either as ognjmx -for read only access or as ognadm) and password as shown on the example below:

![ogn-jconsole1.PNG](/images/wiki/dev-java-ogn-gateway-java/ogn-jconsole1.PNG)

For more information on jconsole's features please refer to this [manual](http://docs.oracle.com/javase/6/docs/technotes/guides/management/jconsole.html)

# Configuration parameters

There is a set of configuration parameters which can be set in order to tune OGN gateway. These parameters can be specified in the ogn.properties, passed to the java process directly as JVM env variables (-Dvariabe=value) or set through system environment variables. In either case the result is the same.  
Unless overwritten, the gateway will use default values for all its parameters. To see the parameters names as well as their default values, please refer to the gateway's [Configuration](https://github.com/wbuczak/ogn-gateway-java/blob/master/src/main/java/org/ogn/gateway/Configuration.java) class definition (parameter names and their default values can be seen annotated with @Value).

Please also note that the whole Configuration class is a JMX bean and all its attributes can be [introspected through JMX](#jmx)

# [OGN gateway for the ATC](/developers/clients/)

OGN gateway with ASTERIX plugin is a good choice for feeding ATC radar consoles with OGN tracks.


## ogn-gateway-web

# Introduction

**[GIT repository](https://github.com/wbuczak/ogn-gateway-web)**

*depends-on: ogn-commons, ogn-client*

OGN gateway-web is a standalone java spring boot application which is meant to serve statistics (in JSON format) + generated charts via HTTP.

# Running the gateway-web in docker

[Docker image](https://hub.docker.com/r/ogndocker/ogn-gateway-web/) is available in Docker Hub repository. That's the easiest and fastest way of launching this app. You can run it on your machine (or in a cloud!) and you don't need to checkout the code, compile, configure, etc.. anymore.

Of course if you still prefer to do it the "classic" way (i.e. checkout sources, build & run the app…) follow the [this tutorial](/developers/clients/) for ogn-gatway (the build steps are practically the same).

## production system deployment topology

A stack of containers is defined in a docker cloud. A reverse proxy [ogn-gateway-web-nginx](https://hub.docker.com/r/ogndocker/ogn-gateway-web-nginx) stands between a user and the ogn-gateway-web container. Only the proxy exposes port (http 80). Proxy serves IGC files and runs server-side python cgi scripts (e.g. rendering igc file list pages). All requests for stats (/rest & /charts) are redirected to the ogn-gateway-web container, on port 8080.

![docker-ogn-gateway-web-deployment-topo.PNG](/images/wiki/dev-java-ogn-gateway-web/docker-ogn-gateway-web-deployment-topo.PNG)

# REST requests

<http://{HOST}:{PORT}/rest>

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | URL | description | example | | --- | --- | --- | | /activerec/{days} | returns a JSON with a list of active receivers within the last N days | <http://stats.ogn.aero/rest/activerec/30> | | /toprange/{count} |  | <http://stats.ogn.aero/rest/toprange/25> | | /toprange-all/{date} |  | <http://stats.ogn.aero/rest/toprange-all/2018-04-29> | | /toprange/{date}/{count} |  | <http://stats.ogn.aero/rest/toprange/2018-04-29/5> | | /topcount/{date}/{count} |  | <http://stats.ogn.aero/rest/topcount/2018-04-29/30> | | /topcount-all/{date} |  | <http://stats.ogn.aero/rest/topcount-all/2018-04-29> | | /topalt-all/{date}/{limit} |  | <http://stats.ogn.aero/rest/topalt-all/2018-04-29/30> | | /topalt-all/{date} |  | <http://stats.ogn.aero/rest/topalt-all/2018-04-29> | |

# CHART requests

<http://{HOST}:{PORT}/charts>

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | URL | description | example | | --- | --- | --- | | /online-rec | draws a chart with active receivers within the last 30 days | <http://stats.ogn.aero/charts//online-rec> | | /online-rec/{days} | draws a chart with active receivers within the last N days | <http://stats.ogn.aero/charts/online-rec/120> | | /dist-aircraft/{days} |  | <http://stats.ogn.aero/charts/dist-aircraft/7> | | /toprec-range/{count} |  | <http://stats.ogn.aero/charts/toprec-range/10> | | /toprec-range/{date}/{count} |  | <http://stats.ogn.aero/charts/toprec-range/2018-04-29/10> | | /toprec-count/{limit} |  | <http://stats.ogn.aero/charts/toprec-count/30> | | /toprec-count/{date}/{limit} |  | <http://stats.ogn.aero/charts/toprec-count/2018-04-29/30> | | /topalt/{date}/{limit} |  | <http://stats.ogn.aero/charts/topalt/2018-04-29/30> | |


## ogn-php

## Basic OGN PHP client

There's a very basic OGN PHP client available. It's main use-case is to provide live-tracking and flight log (IGC) downloads on (for example) a club website.

[GIT repository](https://github.com/dbursem/ogn-client-php)

## OGN to SilentWings interface

[SWiface-PHP](https://github.com/glidernet/SWiface-PHP) OGN to Silent Wings Studio interface (PHP +Python)


## Ogn Gateway - configuration for the ATC

# Gateway setup

![ogn-gateway-with-asterix-plugin.png](/images/wiki/ogn-gateway-java-for-atc/ogn-gateway-with-asterix-plugin.png)

# Narrowing the subscription area

![ogn-gateway-for-atc-subscription.png](/images/wiki/ogn-gateway-java-for-atc/ogn-gateway-for-atc-subscription.png)

Pass the OGN\_GATEWAY\_APRS\_FILTER system variable to your [docker container](https://hub.docker.com/r/ogndocker/ogn-gateway-java) in order to narrow the area of subscription. Otherwise you will be getting tracks from the entire world.

Example:

```
   -e OGN_GATEWAY_APRS_FILTER=r/+46.537/+6.699/115
```


## ogn-commons

## **[GIT repository](https://github.com/wbuczak/ogn-commons-java)**

#### Beacons interfaces

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | class or interface | description | additional info | | --- | --- | --- | | [OgnBeacon](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/OgnBeacon.java) | parent beacon interface with properties common to all beacons regardless of their type |  | | [AircraftBeacon](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/AircraftBeacon.java) | interface of the aircraft beacon |  | | [ReceiverBeacon](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/ReceiverBeacon.java) | interface of the ground receiver beacon |  | | [AircraftDescriptor](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/AircraftDescriptor.java) | static aircraft descriptive information | when subscribed to aircraft beacons, AircraftDescritor is given in a callback (see: ogn-client's [AircraftBeaconListener](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/AircraftBeaconListener.java) for details) | | [AircraftDescriptorProvider](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/descriptor/AircraftDescriptorProvider.java) | interface which all aircraft descriptor providers must implement |  | |

#### AircraftType and AddressType

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | class or interface | description | additional info | | --- | --- | --- | | [AircraftType](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/AircraftType.java) | defines all possible aircraft types handled by the system. The definitions are taken from FLARM spec. |  | | [AddressType](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/beacon/AddressType.java) | defines types of hardware addresses supported by OGN | if type is "OGN", it means a packet originates from a OGN tracker | |

#### Aircraft Descriptor providers

The "core" aircraft beacons do not carry any "descriptive" information about an aircraft, such as e.g. it's registration or competition number. By using descriptor providers you can easily get link these static information to each aircraft beacon received.

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| | class or interface | description | additional info | | --- | --- | --- | | [FileDbDescriptorProvider](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/db/FileDbDescriptorProvider.java) | This AircraftDescriptorProvider resolves AircraftDescriptors from different file databases, e.g. FlarmNetdepricated or OGN db | for an example of how different types of descriptor providers (ONG, FlarmNet..) are created and used, refer to [OgnDemoAircraftBeaconsClient2](https://github.com/wbuczak/ogn-client-java/blob/master/src/main/java/org/ogn/client/demo/OgnDemoAircraftBeaconsClient2.java) | |

#### Other classes

|  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | class or interface | description | additional info | | --- | --- | --- | | [IgcLogger](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/igc/IgcLogger.java) | The Igc logger creates IGC logs. It can work in sync or async (non-blocking) mode |  | | [FlarmNetDb](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/db/flarmnet/FlarmNetDb.java) | Handles FlarmNet db. Flarmnet data can be loaded remotely (e.g. directly from flarmnet) or from a local flarmnet db. file and is kept in the internal cache. Every time refresh() is called the cache is updated. This class is thread-safe! | **Depricated**: Please use OgnDb instead | | [OgnDb](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/db/ogn/OgnDb.java) | Handles OGN db. OGN data can be loaded remotely (e.g. directly from ogn server) or from a local db file. file and is kept in the internal cache. Every time refresh() is called the cache is updated. This class is thread-safe! |  | |

#### Utility classes

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | class or interface | description | additional info | | --- | --- | --- | | [AprsUtils](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/utils/AprsUtils.java) | utility methods handy when decoding OGN APRS messages |  | | [JsonUtils](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/utils/JsonUtils.java) | serialization/deserialization to/from JSON |  | | [StringUtils](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/utils/StringUtils.java) | utility methods converting ASCII to HEX (and vice verca), generating md5 hashes etc.. |  | | [Version](https://github.com/wbuczak/ogn-commons-java/blob/master/src/main/java/org/ogn/commons/utils/Version.java) | conversion of version strings in X.Y.Z format to numeric representation and vice versa |  | |


## Ogndemoaircraftbeaconsclient Output

```
{
  "id" : "FLRDDD428",
  "timestamp" : 1417800281000,
  "lat" : 51.39233333333333,
  "lon" : 21.198166666666665,
  "alt" : 182.0,
  "rawPacket" : "FLRDDD428>APRS,qAS,EPRA:/172441h5123.54N/02111.89E'/A=000597 id06DDD428 -019fpm +0.0rot 54.2dB 0e +29.5kHz gps3x3",
  "receiverName" : "EPRA",
  "track" : 0,
  "groundSpeed" : 0.0,
  "address" : "DDD428",
  "addressType" : "FLARM",
  "aircraftType" : "GLIDER",
  "stealth" : false,
  "climbRate" : -0.1,
  "turnRate" : 0.0,
  "signalStrength" : 54.2,
  "frequencyOffset" : 29.5,
  "gpsStatus" : "3x3",
  "errorCount" : 0,
  "heardAircraftIds" : [ ]
}
{
  "id" : "FLRDDABF5",
  "timestamp" : 1413995898449,
  "lat" : 51.17933333333334,
  "lon" : -1.0330000000000001,
  "alt" : 164.8988,
  "receiverName" : "EGHL",
  "track" : 0,
  "groundSpeed" : 0.0,
  "address" : "DDABF5",
  "addressType" : "FLARM",
  "aircraftType" : "GLIDER",
  "stealth" : false,
  "climbRate" : 0.0,
  "turnRate" : 0.0,
  "signalStrength" : 20.5,
  "frequencyOffset" : -6.8,
  "gpsStatus" : "2x3",
  "errorCount" : 0,
  "heardAircraftIds" : [ "ABF8" ]
}
...
...
```


## Ogndemoaircraftbeaconsclient2 Output

```
*********************************************
{
  "id" : "D-KTCJ",
  "timestamp" : 1418072204000,
  "lat" : 51.74633333333333,
  "lon" : 6.278333333333334,
  "alt" : 14.0,
  "rawPacket" : "D-KTCJ>APRS,qAS,Kalkar:/205644h5144.78N/00616.70E'/A=000046 id053ECE59 +000fpm +0.0rot 30.8dB 0e -1.2kHz gps2x2",
  "receiverName" : "Kalkar",
  "track" : 0,
  "groundSpeed" : 0.0,
  "address" : "3ECE59",
  "addressType" : "ICAO",
  "aircraftType" : "GLIDER",
  "stealth" : false,
  "climbRate" : 0.0,
  "turnRate" : 0.0,
  "signalStrength" : 30.8,
  "frequencyOffset" : -1.2,
  "gpsStatus" : "2x2",
  "errorCount" : 0,
  "heardAircraftIds" : [ ]
}

{  <--   information resolved by the FileDbDescriptorProvider<FlarmNetDb>
  "regNumber" : "D-KTCJ",
  "cn" : "",
  "owner" : "DH",
  "homeBase" : "",
  "model" : "Duo Discus t",
  "freq" : ""
}
*********************************************
{
  "id" : "ZK-GSC",
  "timestamp" : 1418072522000,
  "lat" : -44.4875,
  "lon" : 169.9888333333334,
  "alt" : 428.9,
  "rawPacket" : "ZK-GSC>APRS,qAS,Omarama:/210202h4429.25S/16959.33E'/A=001407 id05C821EA +020fpm +0.0rot 16.8dB 0e -3.1kHz gps1x3 hear1084 hearB597 hearB598",
  "receiverName" : "Omarama",
  "track" : 0,
  "groundSpeed" : 0.0,
  "address" : "C821EA",
  "addressType" : "ICAO",
  "aircraftType" : "GLIDER",
  "stealth" : false,
  "climbRate" : 0.1,
  "turnRate" : 0.0,
  "signalStrength" : 16.8,
  "frequencyOffset" : -3.1,
  "gpsStatus" : "1x3",
  "errorCount" : 0,
  "heardAircraftIds" : [ "B597", "B598", "1084" ]
}
{   <--   information resolved by the FileDbDescriptorProvider<FlarmNetDb>
  "regNumber" : "ZK-GSC",
  "cn" : "7C",
  "owner" : "Melissa Jenkins",
  "homeBase" : "NZOA",
  "model" : "LS-4",
  "freq" : "133.550"
}
*********************************************
{
  "id" : "FLRDF0A52",
  "timestamp" : 1418308096000,
  "lat" : 46.978333333333325,
  "lon" : 7.1295,
  "alt" : 428.9,
  "rawPacket" : "FLRDF0A52>APRS,qAS,LSTB:/142816h4658.70N/00707.77Ez/A=001407 id02DF0A52 -039fpm +0.0rot 53.8dB 0e +51.2kHz gps7x7",
  "receiverName" : "LSTB",
  "track" : 0,
  "groundSpeed" : 0.0,
  "address" : "DF0A52",
  "addressType" : "FLARM",
  "aircraftType" : "UNKNOWN",
  "stealth" : false,
  "climbRate" : -0.2,
  "turnRate" : 0.0,
  "signalStrength" : 53.8,
  "frequencyOffset" : 51.2,
  "gpsStatus" : "7x7",
  "errorCount" : 0,
  "heardAircraftIds" : [ ]
}

{  <--   no information found when asking neither FileDbDescriptorProvider<OgnDb> nor FileDbDescriptorProvider<FlarmNetDb>, therefore the third one (custom) was asked - and thus the output:
  "regNumber" : "SP-NZA",
  "cn" : "ZA",
  "owner" : "Private",
  "homeBase" : "EPML",
  "model" : "Cessna 172S",
  "freq" : "122.500"
}
*********************************************
```
