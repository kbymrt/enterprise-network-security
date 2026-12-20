# Multi-site validation plan
Use Packet Tracer or an isolated network emulator.

1. Build HQ and branch LANs using the addressing plan; reserve first usable IPs for gateway interfaces.
2. Use separate VLANs and trunk only required VLANs. Configure port security on endpoint ports; place unused ports in an unused VLAN and shut them down.
3. Design an OSPF backbone (area 0) and branch area 10 using an area border router; confirm interface area assignment and neighbor state. Use a dedicated transit subnet.
4. For an optional BGP lab, connect a separate test AS with explicit prefix advertisement/filtering and verify AS_PATH. Do not advertise private lab routes outside the isolated topology.
5. GRE may provide a routed overlay; it is not encryption. Use authenticated encrypted transport where confidentiality is required.
6. Apply the proposed server ACL in the intended direction; verify authorized and denied traffic from each segment. Design separate controls for any other destinations.
7. Review DHCP snooping, DAI and trust boundaries; validate with expected DHCP and ARP behavior.

## Useful checks
show ip route, show ip ospf neighbor, show ip bgp summary, show interfaces tunnel, show access-lists, show ip dhcp snooping, show ip arp inspection, show port-security.

Collect a real topology screenshot, successful and denied flow evidence, and route/neighbor output before claiming a live deployment.
