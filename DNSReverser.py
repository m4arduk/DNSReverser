#!/usr/bin/env python3

# Quick script that attempts to find the reverse DNS info
# from a provided IP range.

import argparse
import os
import socket
import sys
from netaddr import IPNetwork


def cli_parser():
    parser = argparse.ArgumentParser(
        description="DNSReverser takes IP addresses and tries to find its hostname."
    )

    parser.add_argument(
        "-f", metavar="ips.txt",
        help="File containing IPs to resolve hostnames for."
    )
    parser.add_argument(
        "-ip", metavar='192.168.1.1',
        help="Used to find hostname about a specific IP."
    )
    parser.add_argument(
        "-cidr", metavar='192.168.1.0/24',
        help="Used to find hostnames about a specific CIDR range."
    )

    args = parser.parse_args()

    # Ensure only ONE argument is provided
    provided = [args.f, args.ip, args.cidr]
    if sum(x is not None for x in provided) != 1:
        print("[*] ERROR: Please provide exactly one option: -f, -ip, or -cidr")
        sys.exit(1)

    return args.f, args.ip, args.cidr


def rdns_lookup(ip_address):
    try:
        reverse_dns = socket.gethostbyaddr(ip_address)[0]
        script_out = f"{ip_address.strip()} {reverse_dns}\n"

        with open('reverse_dns_results.txt', 'a') as rev_results:
            rev_results.write(script_out)

        print(f"[+] {ip_address} -> {reverse_dns}")

    except socket.herror:
        print(f"[-] No Reverse DNS for {ip_address}.")
    except Exception as e:
        print(f"[!] Error resolving {ip_address}: {e}")


def cidr_net(cidr_range):
    return IPNetwork(cidr_range)


def file_read(input_file):
    with open(input_file, 'r') as f:
        return f.readlines()


def title():
    os.system('clear' if os.name != 'nt' else 'cls')

    print("############################################################")
    print("#                    Reverse DNS Scanner                   #")
    print("############################################################\n")
    print("Starting Reverse DNS Scan...\n")


if __name__ == '__main__':

    cli_file, cli_ip, cli_cidr = cli_parser()

    title()

    if cli_cidr:
        for ip_add in cidr_net(cli_cidr):
            rdns_lookup(str(ip_add).strip())

    elif cli_file:
        for ip_add_file in file_read(cli_file):
            rdns_lookup(ip_add_file.strip())

    elif cli_ip:
        rdns_lookup(cli_ip.strip())

    print("\nScan Completed! Check the output file!\n")

