import socket
import struct
import textwrap

def main():
    # Create a raw socket to listen to incoming packets
    # Note: This requires root/admin privileges
    try:
        conn = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(3))
        print("[*] Sniffer started successfully. Listening for network traffic...")
    except PermissionError:
        print("[!] Permission Denied. Please run the script as Administrator/Root.")
        return

    while True:
        raw_data, addr = conn.recvfrom(65536)
        dest_mac, src_mac, eth_proto, data = ethernet_frame(raw_data)
        
        print('\n' + '='*50)
        print('Ethernet Frame:')
        print(f'  Destination MAC : {dest_mac}')
        print(f'  Source MAC      : {src_mac}')
        print(f'  Protocol        : {eth_proto}')

# Unpack the ethernet frame
def ethernet_frame(data):
    # Unpack the first 14 bytes (6 bytes dest MAC, 6 bytes src MAC, 2 bytes protocol)
    dest_mac, src_mac, proto = struct.unpack('! 6s 6s H', data[:14])
    return get_mac_addr(dest_mac), get_mac_addr(src_mac), socket.htons(proto), data[14:]

# Format the MAC address into a standard human-readable format (AA:BB:CC:DD:EE:FF)
def get_mac_addr(bytes_addr):
    bytes_str = map('{:02x}'.format, bytes_addr)
    return ':'.join(bytes_str).upper()

if __name__ == '__main__':
    main()