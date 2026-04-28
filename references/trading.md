# Trading Reference

## Scope

- Market discovery and API binding checks
- Order create/update/cancel
- Order detail and fills query
- Paired-order execution flow
- Optional completion notification (OpenClaw-oriented)

## Routing

- "List exchange APIs" -> `list_exchange_apis.py`
- "Get market quote" -> `get_market_data.py`
- "Create order" -> `create_master_order.py`
- "Create paired order" -> `create_paired_order.py`
- "Update order" -> `update_master_order.py`
- "Cancel order" -> `cancel_master_order.py`
- "List orders" -> `get_master_orders.py`
- "Get order detail" -> `get_master_order_detail.py`
- "Get fills" -> `get_order_fills.py`

## Mandatory Pre-Check Before Any Order Write (P0)

```bash
python3 scripts/get_market_data.py --symbol <symbol> --type ticker
python3 scripts/list_exchange_apis.py --exchange <exchange> --page 1 --page-size 20
```

## Parameter Validation Rules (P0)

1. `--total-quantity` and `--order-notional` are mutually exclusive.
2. If `--is-target-position` is set, use `--total-quantity` only.
3. `PERP` orders must include `--margin-type` (`U` or `C`).
4. Supported enums only:
   - exchange: `Binance` / `OKX` / `LTP` / `Deribit` / `Hyperliquid`
   - market-type: `SPOT` / `PERP` / `FUTURES`
   - side: `buy` / `sell`
5. Time format standards:
   - `get_master_orders.py` and `get_order_fills.py`: ISO 8601
   - `get_tca_analysis.py`: Unix milliseconds

## Risk Check Rules (P0)

### Spot

1. If quantity mode is used, compute notional as `quantity * current_price`.
2. Check quote-asset available balance before submit.
3. If available balance < order notional, mark as insufficient and require explicit reconfirmation.

### Perp/Futures

1. Select account-type-specific scripts from `list_exchange_apis.py` (`isPm`):
   - PM account: `get_pm_positions.py` + `get_pm_margin.py`
   - Normal account: `get_fapi_positions.py` + `get_fapi_margin.py`
2. Read leverage from current position when available.
3. Estimate required margin as `order_notional / leverage`.
4. Compare required margin with available margin before submit.
5. If margin is tight, show clear risk notice and require explicit reconfirmation.

## Paired Order Rules (P0)

1. Use `create_paired_order.py` for paired execution.
2. Do not simulate paired flow by running `create_master_order.py` twice.
3. Return both order IDs explicitly.

## Cancellation Rules (P0)

1. For multiple cancellations, execute sequentially and verify each result.
2. Do not assume cancellation success from command invocation alone.

## Pagination Rules

1. Preserve `total`, `page`, and `pageSize`.
2. If `total > pageSize`, explicitly state current page coverage.

## Notification Note

- `notify_order_complete.py` is optional and OpenClaw-oriented.
- Generic hosted agents should use direct status queries as the default flow.
