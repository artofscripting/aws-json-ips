"""Example usage for the aws_json_ips library."""

from aws_json_ips import AWSIPQuery, get_aws_ip_cidrs


def main() -> None:
    result = get_aws_ip_cidrs()
    query = AWSIPQuery.from_cidrs(result.cidrs)

    print(f"AWS sync token: {result.sync_token}")
    print(f"AWS create date: {result.create_date}")
    print(f"Selected prefixes: {result.selected_prefix_count}")

    print(f"\nResolved CIDRs: {len(result.cidrs)}")
    for cidr in result.cidrs:
        print(cidr)

    print("\nMembership and overlap checks:")
    checks = (
        "3.5.140.0/22",
        "3.5.140.0-3.5.143.255",
        "1.1.1.1",
    )
    for value in checks:
        contains = query.contains(value)
        collides = query.collides(value)
        print(f"{value}: contains={contains}, collides={collides}")


if __name__ == "__main__":
    main()