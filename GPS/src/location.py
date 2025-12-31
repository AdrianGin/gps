import re
import webbrowser

def parse_gpgga(nmea_sentence):
    """Parse the $GPGGA sentence and return latitude and longitude."""
    gga_pattern = r'^\$GPGGA,\d{6}\.\d{2},(\d{2})(\d{2}\.\d{4})([NS]),(\d{3})(\d{2}\.\d{4})([EW])'
    
    match = re.match(gga_pattern, nmea_sentence)
    if match:
        lat_deg = int(match.group(1))
        lat_min = float(match.group(2))
        lat_dir = match.group(3)

        lon_deg = int(match.group(4))
        lon_min = float(match.group(5))
        lon_dir = match.group(6)

        latitude = lat_deg + (lat_min / 60)
        longitude = lon_deg + (lon_min / 60)

        if lat_dir == 'S':
            latitude = -latitude
        if lon_dir == 'W':
            longitude = -longitude

        return latitude, longitude
    else:
        return None, None

def parse_gngga(nmea_sentence):
    """Parse the $GNGGA sentence and return latitude and longitude."""
    gngga_pattern = r'^\$GNGGA,(\d{6}\.\d{3}),(\d{2})(\d{2}\.\d+),([NS]),(\d{3})(\d{2}\.\d+),([EW]),(\d),(\d{2}),([\d.]+),([\d.]+)'
    match = re.match(gngga_pattern, nmea_sentence)
    if match:
        # Time (HHMMSS.sss)
        time = match.group(1)

        # Latitude
        lat_deg = int(match.group(2))
        lat_min = float(match.group(3))
        lat_dir = match.group(4)

        # Longitude
        lon_deg = int(match.group(5))
        lon_min = float(match.group(6))
        lon_dir = match.group(7)

        # Fix status
        fix_status = match.group(8)

        # Number of satellites
        num_satellites = match.group(9)

        # HDOP (Horizontal Dilution of Precision)
        hdop = match.group(10)

        # Altitude
        altitude = match.group(11)

        # Convert latitude and longitude to decimal format
        latitude = lat_deg + (lat_min / 60)
        longitude = lon_deg + (lon_min / 60)

        if lat_dir == 'S':
            latitude = -latitude
        if lon_dir == 'W':
            longitude = -longitude

        # Print parsed data for debugging (optional)
        print(f"Time: {time}, Latitude: {latitude}, Longitude: {longitude}, Fix Status: {fix_status}")
        print(f"Satellites: {num_satellites}, HDOP: {hdop}, Altitude: {altitude} meters")

        return latitude, longitude
    else:
        print("no match")
        return None, None

def parse_gprmc(nmea_sentence):
    """Parse the $GPRMC sentence and return latitude and longitude."""
    rmc_pattern = r'^\$GPRMC,\d{6}\.\d{2},[AV],(\d{2})(\d{2}\.\d{4})([NS]),(\d{3})(\d{2}\.\d{4})([EW])'

    match = re.match(rmc_pattern, nmea_sentence)
    if match:
        lat_deg = int(match.group(1))
        lat_min = float(match.group(2))
        lat_dir = match.group(3)

        lon_deg = int(match.group(4))
        lon_min = float(match.group(5))
        lon_dir = match.group(6)

        latitude = lat_deg + (lat_min / 60)
        longitude = lon_deg + (lon_min / 60)

        if lat_dir == 'S':
            latitude = -latitude
        if lon_dir == 'W':
            longitude = -longitude

        return latitude, longitude
    else:
        return None, None

def open_in_google_maps(latitude, longitude):
    """Open the location in Google Maps."""
    url = f"https://www.google.com/maps?q={latitude},{longitude}"
    print(url)
    webbrowser.open(url)

def main():
    # Prompt user for an NMEA sentence
    nmea_sentence = input("Enter an NMEA sentence (e.g., $GPGGA, $GNGGA, $GPRMC,...): ")

    # Check for different sentence types and parse accordingly
    if nmea_sentence.startswith("$GPGGA"):
        latitude, longitude = parse_gpgga(nmea_sentence)
    elif nmea_sentence.startswith("$GNGGA"):
        latitude, longitude = parse_gngga(nmea_sentence)
    elif nmea_sentence.startswith("$GPRMC"):
        latitude, longitude = parse_gprmc(nmea_sentence)
    else:
        print("Unsupported NMEA sentence type.")
        return

    if latitude is not None and longitude is not None:
        # Open the location in Google Maps
        print(f"Location: Latitude: {latitude}, Longitude: {longitude}")
        open_in_google_maps(latitude, longitude)

if __name__ == "__main__":
    main()
