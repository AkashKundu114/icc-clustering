import fitz

doc = fitz.open('paper/manuscript/main.pdf')
print('Total pages:', len(doc))

target = 'Exploratory Multi-Domain Evaluation'

for page_num in range(len(doc)):
    page = doc[page_num]
    text = page.get_text()
    if target in text:
        print(f'Found on page {page_num + 1} (0-indexed {page_num})')
        rects = page.search_for(target)
        print('Bounding boxes:', rects)
        page_rect = page.rect
        print('Page rect:', page_rect)
        # Check text blocks on this page
        blocks = page.get_text('blocks')
        for b in blocks:
            if target in b[4]:
                print(f'Block y0={b[1]:.1f}, y1={b[3]:.1f}, text={b[4].strip()[:80]}')
        # Check if there are other blocks below it
        blocks_below = [b for b in blocks if b[1] > rects[0].y1]
        print(f'Number of blocks below heading on page {page_num + 1}: {len(blocks_below)}')
        for b in blocks_below:
            print(f'   Below: y0={b[1]:.1f}, y1={b[3]:.1f}, text={b[4].strip()[:80]}')
        if len(blocks_below) == 0:
            print('===> HEADING IS STRANDED AT THE VERY BOTTOM OF THE PAGE!')
        elif len(blocks_below) == 1 and ('Springer Nature' in blocks_below[0][4] or blocks_below[0][3] > page_rect.height - 50):
            print('===> HEADING IS STRANDED (only footer below it)!')
