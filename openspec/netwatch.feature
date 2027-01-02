Feature: Network Watcher Activity and Blocking

  As a network operator
  I want to see services, peer status, netflow history, and block suspicious IPs
  So that I can understand and control outbound connections from my host

  # Validated by the prototype (sim data)

  @prototype
  Scenario: View services with peer status
    Given the watcher is running with sim data
    When I open the Activity panel
    Then I see services "beaconer", "dns-tunnel", and "exfil-monitor"
    And each service shows peers with status active, stale, or disconnected
    And each service has a VirusTotal-style badge

  @prototype
  Scenario: View netflow connection history
    Given the watcher is running
    When I look at Connection history for the last 1h
    Then I see entries with protocol, remote IP:port, relative time, and byte size
    And the view is labeled "netflow"

  @prototype
  Scenario: Generate block rule for a single IP
    Given an IP 203.0.113.8 is selected
    When I choose "Block IP" and Accept
    Then the generated nft rule is "add rule inet snarksentinel input ip saddr 203.0.113.8/32 drop"

  @prototype
  Scenario: Generate block rule for a network
    Given an IP 203.0.113.8 is selected
    When I choose "Block network"
    Then the generated nft rule covers 203.0.113.0/24

  # Aspirational (not yet exercised by prototype)

  @aspirational
  Scenario: Offline geolocation of a remote IP
    Given a remote peer IP
    When the watcher looks it up
    Then it returns country, city, and ASN from a local GeoLite2 or DB-IP database
    And no external network call is made

  @aspirational
  Scenario: Capture traffic with tshark
    Given an interface and a duration
    When I trigger a capture
    Then a pcap file is written and can be analyzed further

  @aspirational
  Scenario: Long-term netflow insights
    Given historical flow data
    When I switch the range to Day or Week
    Then aggregated talkers, protocols, and anomalous patterns are shown
