def calculate_maintenance_fee(line_total_cents: int, maintenance_fee_bps: int) -> int:
    """Calculate maintenance fee based on basis points (1 bps = 0.01%)"""
    return (line_total_cents * maintenance_fee_bps) // 10000

def calculate_highlight_fee(line_total_cents: int, highlight_bps: int, cap_cents: int) -> int:
    """Calculate highlight fee with cap"""
    fee = (line_total_cents * highlight_bps) // 10000
    return min(fee, cap_cents)

def calculate_seller_net(line_total_cents: int, maintenance_fee_cents: int, highlight_fee_cents: int) -> int:
    """Calculate net amount for seller"""
    return line_total_cents - maintenance_fee_cents - highlight_fee_cents
