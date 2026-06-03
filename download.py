from icrawler.builtin import BingImageCrawler
import time
from pathlib import Path

EXCLUDE = '-person -people -cartoon -drawing -illustration -clipart -vector -cooked -soup -salad -dish'

vegetables = {
    'carrot': [
        f'carrot vegetable photo {EXCLUDE}',
        f'carrot fresh isolated {EXCLUDE}',
        f'carrot bunch {EXCLUDE}',
        f'carrot close up {EXCLUDE}',
        f'carrot raw whole {EXCLUDE}',
        f'carrot orange vegetable {EXCLUDE}',
        f'carrot top view {EXCLUDE}',
        f'carrot side view {EXCLUDE}',
        f'carrot white background {EXCLUDE}',
        f'carrot product photo {EXCLUDE}',
    ],
    'cucumber': [
        f'cucumber vegetable photo {EXCLUDE}',
        f'cucumber fresh isolated {EXCLUDE}',
        f'cucumber close up {EXCLUDE}',
        f'cucumber whole {EXCLUDE}',
        f'cucumber raw {EXCLUDE}',
        f'cucumber green vegetable {EXCLUDE}',
        f'cucumber top view {EXCLUDE}',
        f'cucumber side view {EXCLUDE}',
        f'cucumber white background {EXCLUDE}',
        f'cucumber product photo {EXCLUDE}',
    ],
    'potato': [
        f'potato vegetable photo {EXCLUDE}',
        f'potato fresh isolated {EXCLUDE}',
        f'potato raw {EXCLUDE}',
        f'potato close up {EXCLUDE}',
        f'potato whole {EXCLUDE}',
        f'potato brown vegetable {EXCLUDE}',
        f'potato top view {EXCLUDE}',
        f'potato side view {EXCLUDE}',
        f'potato white background {EXCLUDE}',
        f'potato product photo {EXCLUDE}',
    ],
    'tomato': [
        f'tomato vegetable photo {EXCLUDE}',
        f'tomato fresh isolated {EXCLUDE}',
        f'tomato close up {EXCLUDE}',
        f'tomato red {EXCLUDE}',
        f'tomato whole {EXCLUDE}',
        f'tomato raw {EXCLUDE}',
        f'tomato top view {EXCLUDE}',
        f'tomato side view {EXCLUDE}',
        f'tomato white background {EXCLUDE}',
        f'tomato product photo {EXCLUDE}',
    ],
    'onion': [
        f'onion vegetable photo {EXCLUDE}',
        f'onion fresh isolated {EXCLUDE}',
        f'onion close up {EXCLUDE}',
        f'onion whole {EXCLUDE}',
        f'onion raw {EXCLUDE}',
        f'onion yellow vegetable {EXCLUDE}',
        f'onion top view {EXCLUDE}',
        f'onion side view {EXCLUDE}',
        f'onion white background {EXCLUDE}',
        f'onion product photo {EXCLUDE}',
    ],
}

BASE = 'C:/Документы/Vegetables'

splits = {
    'test':  200,
    'train': 1000,
}

for split, target in splits.items():
    for veg, queries in vegetables.items():
        folder = Path(f'{BASE}/{split}/{veg}')
        folder.mkdir(parents=True, exist_ok=True)

        current = len(list(folder.glob('*')))
        print(f"\n{'='*40}")
        print(f"  {split}/{veg}: сейчас {current} | цель {target}")
        print(f"{'='*40}")

        if current >= target:
            print(f"  ✅ Уже достаточно — пропускаю")
            continue

        attempt = 1
        while attempt <= 3:
            for i, query in enumerate(queries, 1):
                current = len(list(folder.glob('*')))
                if current >= target:
                    break
                need = target - current
                print(f"  [{i}/{len(queries)}] → '{query}' (нужно ещё: {need})")
                try:
                    crawler = BingImageCrawler(
                        storage={'root_dir': str(folder)},
                        downloader_threads=4,
                        parser_threads=2,
                    )
                    crawler.crawl(
                        keyword=query,
                        max_num=60,
                        min_size=(200, 200),
                        file_idx_offset='auto'
                    )
                except Exception as e:
                    print(f"  ⚠️ Ошибка: {e}")
                time.sleep(2)


            current = len(list(folder.glob('*')))
            if current >= target:
                print(f"  🎉 Цель достигнута: {current} фото!")
                break
            else:
                print(f"  🔄 Попытка {attempt}/3: {current} фото — нужно ещё {target - current}")
                attempt += 1
                time.sleep(5)

        final = len(list(folder.glob('*')))
        status = "✅" if final >= target else "⚠️"
        print(f"  {status} Итого {split}/{veg}: {final} фото")

print("\n✅ Датасет готов!")
