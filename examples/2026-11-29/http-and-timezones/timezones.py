"""固定历史输入，验证时区换算、日期归属、replace与astimezone区别。"""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import json
import platform

shanghai = ZoneInfo('Asia/Shanghai')
instant = datetime(2026, 11, 28, 23, 30, tzinfo=timezone.utc)
local = instant.astimezone(shanghai)
wrong = instant.replace(tzinfo=shanghai)
ambiguous = datetime(2020, 11, 1, 1, 30, tzinfo=ZoneInfo('America/Los_Angeles'))
result = {
 'python': platform.python_version(), 'platform': platform.platform(),
 'utc': instant.isoformat(), 'shanghai': local.isoformat(),
 'utc_date': str(instant.date()), 'business_date': str(local.date()),
 'same_timestamp': instant.timestamp() == local.timestamp(),
 'replace_result': wrong.isoformat(),
 'replace_shift_seconds': wrong.timestamp() - instant.timestamp(),
 'fold_0_utc': ambiguous.replace(fold=0).astimezone(timezone.utc).isoformat(),
 'fold_1_utc': ambiguous.replace(fold=1).astimezone(timezone.utc).isoformat(),
}
assert str(local.date()) == '2026-11-29'
assert result['same_timestamp'] and result['replace_shift_seconds'] == -28800
assert result['fold_0_utc'] != result['fold_1_utc']
print(json.dumps(result, indent=2))
