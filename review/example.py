"""Compare fictional court snapshots. A missed read preserves the last good time."""
def update(state, at, rows):
    seen, last = state
    if rows is None:
        return state, ['unknown since '+last]
    seen = seen.copy()
    changes = []
    for (court, case, number), text in rows:
        if (court, case) != ('Example District', 'DEMO-01'):
            continue
        if number not in seen:
            changes.append(f'new {number}')
        elif seen[number] != text:
            changes.append(f'correction {number}')
        seen[number] = text
    return (seen, at), changes

def entry(n, text, case='DEMO-01'):
    return (('Example District', case, n), text)

a, b, c = entry(10, 'Motion filed'), entry(11, 'Response filed'), entry(12, 'Hearing set')
state, _ = update(({}, ''), '08:00', [a, b])
for at, rows, expected in [
    ('09:00', [b,a], []), ('11:00', [c,b,a], ['new 12']),
    ('13:00', None, ['unknown since 11:00']),
    ('15:00', [entry(12,'Other case','DEMO-02'),c], []),
    ('16:00', [entry(12,'Hearing moved')], ['correction 12'])]:
    state, result = update(state, at, rows)
    if expected != result:
        raise ValueError((at, result))
    print(at, result or 'No new entry for DEMO-01')
