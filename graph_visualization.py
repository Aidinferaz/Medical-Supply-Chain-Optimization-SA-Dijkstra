import networkx as nx
import matplotlib.pyplot as plt

nodes_sma = [
    'Teknik Informatika ITS','SMA Katolik ST. Louis 1', 'SMAN 5 Surabaya', 'SMAS Santa Maria', 'SMAN 15 Surabaya',
    'SMAN 2 Surabaya', 'SMAS Al Hikmah Surabaya', 'SMAN 6 Surabaya', 'SMAN 16 Surabaya',
    'SMA Islam Terpadu Al Uswah', 'MAS Unggulan Amanatul Ummah Surabaya', 'SMAN 1 Surabaya',
    'SMAN 20 Surabaya', 'SMAN 13 Surabaya', 'SMAN 17 Surabaya', 'SMAN 4 Surabaya'
]

graph_sma = {
    'Teknik Informatika ITS': [
        ('SMA Katolik ST. Louis 1', 7.2),
        ('SMAN 5 Surabaya', 8.6),
        ('SMAS Santa Maria', 7.8),
        ('SMAN 15 Surabaya', 15.6),
        ('SMAN 2 Surabaya', 8.6),
        ('SMAS Al Hikmah Surabaya', 15.6),
        ('SMAN 6 Surabaya', 9.7),
        ('SMAN 16 Surabaya', 8.3),
        ('SMA Islam Terpadu Al Uswah', 7.2),
        ('MAS Unggulan Amanatul Ummah Surabaya', 13.3),
        ('SMAN 1 Surabaya', 9.3),
        ('SMAN 20 Surabaya', 6.9),
        ('SMAN 13 Surabaya', 19.6),
        ('SMAN 17 Surabaya', 9.4),
        ('SMAN 4 Surabaya', 6.7)
    ],
    'SMA Katolik ST. Louis 1': [
        ('Teknik Informatika ITS',7.2),
        ('SMAN 5 Surabaya', 3.3),
        ('SMAS Santa Maria', 0.55),
        ('SMAN 15 Surabaya', 9.2),
        ('SMAN 2 Surabaya', 3.3),
        ('SMAS Al Hikmah Surabaya', 8.1),
        ('SMAN 6 Surabaya', 3.6),
        ('SMAN 16 Surabaya', 5.9),
        ('SMA Islam Terpadu Al Uswah', 9.1),
        ('MAS Unggulan Amanatul Ummah Surabaya', 6.8),
        ('SMAN 1 Surabaya', 3.7),
        ('SMAN 20 Surabaya', 8.4),
        ('SMAN 13 Surabaya', 12.0),
        ('SMAN 17 Surabaya', 8.7),
        ('SMAN 4 Surabaya', 3.8)
    ],
    'SMAN 5 Surabaya': [
        ('Teknik Informatika ITS',8.6),
        ('SMA Katolik ST. Louis 1', 3.3),
        ('SMAS Santa Maria', 3.9),
        ('SMAN 15 Surabaya', 12.0),
        ('SMAN 2 Surabaya', 0.01),
        ('SMAS Al Hikmah Surabaya', 13.0),
        ('SMAN 6 Surabaya', 1.8),
        ('SMAN 16 Surabaya', 7.1),
        ('SMA Islam Terpadu Al Uswah', 10.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 10.2),
        ('SMAN 1 Surabaya', 0.04),
        ('SMAN 20 Surabaya', 10.0),
        ('SMAN 13 Surabaya', 16.0),
        ('SMAN 17 Surabaya', 11.0),
        ('SMAN 4 Surabaya', 1.9)
    ],
    'SMAS Santa Maria': [
        ('Teknik Informatika ITS',7.8),
        ('SMA Katolik ST. Louis 1', 0.55),
        ('SMAN 5 Surabaya', 3.9),
        ('SMAN 15 Surabaya', 8.5),
        ('SMAN 2 Surabaya', 3.7),
        ('SMAS Al Hikmah Surabaya', 7.4),
        ('SMAN 6 Surabaya', 2.9),
        ('SMAN 16 Surabaya', 5.2),
        ('SMA Islam Terpadu Al Uswah', 8.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 6.1),
        ('SMAN 1 Surabaya', 4.1),
        ('SMAN 20 Surabaya', 8.1),
        ('SMAN 13 Surabaya', 12.0),
        ('SMAN 17 Surabaya', 8.4),
        ('SMAN 4 Surabaya', 4.2)
    ],
    'SMAN 15 Surabaya': [
        ('Teknik Informatika ITS', 15.6),
        ('SMA Katolik ST. Louis 1', 9.2),
        ('SMAN 5 Surabaya', 12.0),
        ('SMAS Santa Maria', 8.5),
        ('SMAN 2 Surabaya', 12.0),
        ('SMAS Al Hikmah Surabaya', 2.5),
        ('SMAN 6 Surabaya', 11.0),
        ('SMAN 16 Surabaya', 7.6),
        ('SMA Islam Terpadu Al Uswah', 12.0),
        ('MAS Unggulan Amanatul Ummah Surabaya', 4.5),
        ('SMAN 1 Surabaya', 12.0),
        ('SMAN 20 Surabaya', 11.0),
        ('SMAN 13 Surabaya', 13.0),
        ('SMAN 17 Surabaya', 8.6),
        ('SMAN 4 Surabaya', 12.0)
    ],
    'SMAN 2 Surabaya': [
        ('Teknik Informatika ITS', 8.6),
        ('SMA Katolik ST. Louis 1', 3.3),
        ('SMAN 5 Surabaya', 0.01),
        ('SMAS Santa Maria', 3.7),
        ('SMAN 15 Surabaya', 12.0),
        ('SMAS Al Hikmah Surabaya', 13.0),
        ('SMAN 6 Surabaya', 1.8),
        ('SMAN 16 Surabaya', 7.1),
        ('SMA Islam Terpadu Al Uswah', 10.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 10.2),
        ('SMAN 1 Surabaya', 0.04),
        ('SMAN 20 Surabaya', 10.0),
        ('SMAN 13 Surabaya', 16.0),
        ('SMAN 17 Surabaya', 11.0),
        ('SMAN 4 Surabaya', 1.9)
    ],
    'SMAS Al Hikmah Surabaya': [
        ('Teknik Informatika ITS', 15.6),
        ('SMA Katolik ST. Louis 1', 8.1),
        ('SMAN 5 Surabaya', 13.0),
        ('SMAS Santa Maria', 7.4),
        ('SMAN 15 Surabaya', 2.5),
        ('SMAN 2 Surabaya', 13.0),
        ('SMAN 6 Surabaya', 10.1),
        ('SMAN 16 Surabaya', 6.8),
        ('SMA Islam Terpadu Al Uswah', 11.2),
        ('MAS Unggulan Amanatul Ummah Surabaya', 3.8),
        ('SMAN 1 Surabaya', 11.5),
        ('SMAN 20 Surabaya', 10.9),
        ('SMAN 13 Surabaya', 10.8),
        ('SMAN 17 Surabaya', 7.8),
        ('SMAN 4 Surabaya', 10.8)
    ],
    'SMAN 6 Surabaya': [
        ('Teknik Informatika ITS', 9.7),
        ('SMA Katolik ST. Louis 1', 3.6),
        ('SMAN 5 Surabaya', 1.8),
        ('SMAS Santa Maria', 2.9),
        ('SMAN 15 Surabaya', 11.0),
        ('SMAN 2 Surabaya', 1.8),
        ('SMAS Al Hikmah Surabaya', 10.1),
        ('SMAN 16 Surabaya', 7.3),
        ('SMA Islam Terpadu Al Uswah', 10.6),
        ('MAS Unggulan Amanatul Ummah Surabaya', 8.7),
        ('SMAN 1 Surabaya', 1.3),
        ('SMAN 20 Surabaya', 10.2),
        ('SMAN 13 Surabaya', 13.2),
        ('SMAN 17 Surabaya', 10.5),
        ('SMAN 4 Surabaya', 2.2)
    ],
    'SMAN 16 Surabaya': [
        ('Teknik Informatika ITS', 8.3),
        ('SMA Katolik ST. Louis 1', 5.9),
        ('SMAN 5 Surabaya', 7.1),
        ('SMAS Santa Maria', 5.2),
        ('SMAN 15 Surabaya', 7.6),
        ('SMAN 2 Surabaya', 7.1),
        ('SMAS Al Hikmah Surabaya', 6.8),
        ('SMAN 6 Surabaya', 7.3),
        ('SMA Islam Terpadu Al Uswah', 5.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 5.1),
        ('SMAN 1 Surabaya', 8.5),
        ('SMAN 20 Surabaya', 5.0),
        ('SMAN 13 Surabaya', 15.0),
        ('SMAN 17 Surabaya', 5.0),
        ('SMAN 4 Surabaya', 6.1)
    ],
    'SMA Islam Terpadu Al Uswah': [
        ('Teknik Informatika ITS', 7.2),
        ('SMA Katolik ST. Louis 1', 9.1),
        ('SMAN 5 Surabaya', 10.4),
        ('SMAS Santa Maria', 8.4),
        ('SMAN 15 Surabaya', 12.0),
        ('SMAN 2 Surabaya', 10.4),
        ('SMAS Al Hikmah Surabaya', 11.2),
        ('SMAN 6 Surabaya', 10.6),
        ('SMAN 16 Surabaya', 5.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 8.0),
        ('SMAN 1 Surabaya', 10.0),
        ('SMAN 20 Surabaya', 9.2),
        ('SMAN 13 Surabaya', 14.4),
        ('SMAN 17 Surabaya', 6.0),
        ('SMAN 4 Surabaya', 10.4)
    ],
    'MAS Unggulan Amanatul Ummah Surabaya': [
        ('Teknik Informatika ITS', 13.3),
        ('SMA Katolik ST. Louis 1', 6.8),
        ('SMAN 5 Surabaya', 10.2),
        ('SMAS Santa Maria', 6.1),
        ('SMAN 15 Surabaya', 4.5),
        ('SMAN 2 Surabaya', 10.2),
        ('SMAS Al Hikmah Surabaya', 3.8),
        ('SMAN 6 Surabaya', 8.7),
        ('SMAN 16 Surabaya', 5.1),
        ('SMA Islam Terpadu Al Uswah', 8.0),
        ('SMAN 1 Surabaya', 9.7),
        ('SMAN 20 Surabaya', 8.8),
        ('SMAN 13 Surabaya', 10.0),
        ('SMAN 17 Surabaya', 7.8),
        ('SMAN 4 Surabaya', 8.5)
    ],
    'SMAN 1 Surabaya': [
        ('Teknik Informatika ITS', 9.3),
        ('SMA Katolik ST. Louis 1', 3.7),
        ('SMAN 5 Surabaya', 0.04),
        ('SMAS Santa Maria', 4.1),
        ('SMAN 15 Surabaya', 12.0),
        ('SMAN 2 Surabaya', 0.04),
        ('SMAS Al Hikmah Surabaya', 11.5),
        ('SMAN 6 Surabaya', 1.3),
        ('SMAN 16 Surabaya', 8.5),
        ('SMA Islam Terpadu Al Uswah', 10.0),
        ('MAS Unggulan Amanatul Ummah Surabaya', 9.7),
        ('SMAN 20 Surabaya', 9.9),
        ('SMAN 13 Surabaya', 16.0),
        ('SMAN 17 Surabaya', 11.0),
        ('SMAN 4 Surabaya', 1.9)
    ],
    'SMAN 20 Surabaya': [
        ('Teknik Informatika ITS', 6.9),
        ('SMA Katolik ST. Louis 1', 8.4),
        ('SMAN 5 Surabaya', 10.0),
        ('SMAS Santa Maria', 8.1),
        ('SMAN 15 Surabaya', 11.0),
        ('SMAN 2 Surabaya', 10.0),
        ('SMAS Al Hikmah Surabaya', 10.9),
        ('SMAN 6 Surabaya', 10.2),
        ('SMAN 16 Surabaya', 5.0),
        ('SMA Islam Terpadu Al Uswah', 9.2),
        ('MAS Unggulan Amanatul Ummah Surabaya', 8.8),
        ('SMAN 1 Surabaya', 9.9),
        ('SMAN 13 Surabaya', 14.0),
        ('SMAN 17 Surabaya', 8.2),
        ('SMAN 4 Surabaya', 10.2)
    ],
    'SMAN 13 Surabaya': [
        ('Teknik Informatika ITS', 19.6),
        ('SMA Katolik ST. Louis 1', 12.0),
        ('SMAN 5 Surabaya', 16.0),
        ('SMAS Santa Maria', 12.0),
        ('SMAN 15 Surabaya', 13.0),
        ('SMAN 2 Surabaya', 16.0),
        ('SMAS Al Hikmah Surabaya', 10.8),
        ('SMAN 6 Surabaya', 13.2),
        ('SMAN 16 Surabaya', 15.0),
        ('SMA Islam Terpadu Al Uswah', 14.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 10.0),
        ('SMAN 1 Surabaya', 16.0),
        ('SMAN 20 Surabaya', 14.0),
        ('SMAN 17 Surabaya', 8.3),
        ('SMAN 4 Surabaya', 13.0)
    ],
    'SMAN 17 Surabaya': [
        ('Teknik Informatika ITS', 9.4),
        ('SMA Katolik ST. Louis 1', 8.7),
        ('SMAN 5 Surabaya', 11.0),
        ('SMAS Santa Maria', 8.4),
        ('SMAN 15 Surabaya', 8.6),
        ('SMAN 2 Surabaya', 11.0),
        ('SMAS Al Hikmah Surabaya', 7.8),
        ('SMAN 6 Surabaya', 10.5),
        ('SMAN 16 Surabaya', 5.0),
        ('SMA Islam Terpadu Al Uswah', 6.0),
        ('MAS Unggulan Amanatul Ummah Surabaya', 7.8),
        ('SMAN 1 Surabaya', 11.0),
        ('SMAN 20 Surabaya', 8.2),
        ('SMAN 13 Surabaya', 8.3),
        ('SMAN 4 Surabaya', 10.5)
    ],
    'SMAN 4 Surabaya': [
        ('Teknik Informatika ITS', 6.7),
        ('SMA Katolik ST. Louis 1', 3.8),
        ('SMAN 5 Surabaya', 1.9),
        ('SMAS Santa Maria', 4.2),
        ('SMAN 15 Surabaya', 12.0),
        ('SMAN 2 Surabaya', 1.9),
        ('SMAS Al Hikmah Surabaya', 10.8),
        ('SMAN 6 Surabaya', 2.2),
        ('SMAN 16 Surabaya', 6.1),
        ('SMA Islam Terpadu Al Uswah', 10.4),
        ('MAS Unggulan Amanatul Ummah Surabaya', 8.5),
        ('SMAN 1 Surabaya', 1.9),
        ('SMAN 20 Surabaya', 10.2),
        ('SMAN 13 Surabaya', 13.0),
        ('SMAN 17 Surabaya', 10.5)
    ]
}


nodes_apotek = [
    'Base (Pondok Mutiara Sidoarjo)', 'Apotek K24 Jati Sidoarjo', 'Apotek K24 Pondok Jati Sidoarjo',
    'Apotek Kimia Farma 180 Pahlawan', 'Apotek Kimia Farma Diponegoro', 'Forza Apotik', 'Apotek Morinda',
    'Apotik Tujuh', 'Apotik Sri Mentari', 'Apotek Gama', 'Viva Apotek Bluru Kidul', 'Apotek Nurmi', 'Apotek Tawang'
]

graph_apotek = {
    'Base (Pondok Mutiara Sidoarjo)': [
        ('Apotek K24 Jati Sidoarjo', 0.75),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.1),
        ('Apotek Kimia Farma 180 Pahlawan', 2.3),
        ('Apotek Kimia Farma Diponegoro', 3.9),
        ('Forza Apotik', 2.7),
        ('Apotek Morinda', 4.3),
        ('Apotik Tujuh', 3.5),
        ('Apotik Sri Mentari', 4.5),
        ('Apotek Gama', 3.6),
        ('Viva Apotek Bluru Kidul', 4.5),
        ('Apotek Nurmi', 6.6),
        ('Apotek Tawang', 3.0)
    ],
    'Apotek K24 Jati Sidoarjo': [
        ('Base (Pondok Mutiara Sidoarjo)', 0.75),
        ('Apotek K24 Pondok Jati Sidoarjo', 1.9),
        ('Apotek Kimia Farma 180 Pahlawan', 2.2),
        ('Apotek Kimia Farma Diponegoro', 3.8),
        ('Forza Apotik', 2.6),
        ('Apotek Morinda', 4.2),
        ('Apotik Tujuh', 3.4),
        ('Apotik Sri Mentari', 4.4),
        ('Apotek Gama', 3.5),
        ('Viva Apotek Bluru Kidul', 4.4),
        ('Apotek Nurmi', 6.5),
        ('Apotek Tawang', 2.9)
    ],
    'Apotek K24 Pondok Jati Sidoarjo': [
        ('Base (Pondok Mutiara Sidoarjo)', 2.1),
        ('Apotek K24 Jati Sidoarjo', 1.9),
        ('Apotek Kimia Farma 180 Pahlawan', 1.4),
        ('Apotek Kimia Farma Diponegoro', 3.0),
        ('Forza Apotik', 1.9),
        ('Apotek Morinda', 3.5),
        ('Apotik Tujuh', 2.7),
        ('Apotik Sri Mentari', 3.6),
        ('Apotek Gama', 2.8),
        ('Viva Apotek Bluru Kidul', 3.6),
        ('Apotek Nurmi', 5.8),
        ('Apotek Tawang', 2.2)
    ],
    'Apotek Kimia Farma 180 Pahlawan': [
        ('Base (Pondok Mutiara Sidoarjo)', 2.3),
        ('Apotek K24 Jati Sidoarjo', 2.2),
        ('Apotek K24 Pondok Jati Sidoarjo', 1.4),
        ('Apotek Kimia Farma Diponegoro', 2.8),
        ('Forza Apotik', 1.2),
        ('Apotek Morinda', 2.8),
        ('Apotik Tujuh', 2.0),
        ('Apotik Sri Mentari', 3.0),
        ('Apotek Gama', 2.1),
        ('Viva Apotek Bluru Kidul', 3.0),
        ('Apotek Nurmi', 5.1),
        ('Apotek Tawang', 1.9)
    ],
    'Apotek Kimia Farma Diponegoro': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.9),
        ('Apotek K24 Jati Sidoarjo', 3.8),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.0),
        ('Apotek Kimia Farma 180 Pahlawan', 2.8),
        ('Forza Apotik', 0.9),
        ('Apotek Morinda', 2.5),
        ('Apotik Tujuh', 1.7),
        ('Apotik Sri Mentari', 1.5),
        ('Apotek Gama', 0.6),
        ('Viva Apotek Bluru Kidul', 2.6),
        ('Apotek Nurmi', 4.8),
        ('Apotek Tawang', 3.6)
    ],
    'Forza Apotik': [
        ('Base (Pondok Mutiara Sidoarjo)', 2.7),
        ('Apotek K24 Jati Sidoarjo', 2.6),
        ('Apotek K24 Pondok Jati Sidoarjo', 1.9),
        ('Apotek Kimia Farma 180 Pahlawan', 1.2),
        ('Apotek Kimia Farma Diponegoro', 0.9),
        ('Apotek Morinda', 1.6),
        ('Apotik Tujuh', 0.8),
        ('Apotik Sri Mentari', 1.8),
        ('Apotek Gama', 0.9),
        ('Viva Apotek Bluru Kidul', 1.7),
        ('Apotek Nurmi', 3.9),
        ('Apotek Tawang', 2.7)
    ],
    'Apotek Morinda': [
        ('Base (Pondok Mutiara Sidoarjo)', 4.3),
        ('Apotek K24 Jati Sidoarjo', 4.2),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.5),
        ('Apotek Kimia Farma 180 Pahlawan', 2.8),
        ('Apotek Kimia Farma Diponegoro', 2.5),
        ('Forza Apotik', 1.6),
        ('Apotik Tujuh', 2.3),
        ('Apotik Sri Mentari', 4.1),
        ('Apotek Gama', 3.3),
        ('Viva Apotek Bluru Kidul', 0.5),
        ('Apotek Nurmi', 1.7),
        ('Apotek Tawang', 2.6)
    ],
    'Apotik Tujuh': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.5),
        ('Apotek K24 Jati Sidoarjo', 3.4),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.7),
        ('Apotek Kimia Farma 180 Pahlawan', 2.0),
        ('Apotek Kimia Farma Diponegoro', 1.7),
        ('Forza Apotik', 0.8),
        ('Apotek Morinda', 2.3),
        ('Apotik Sri Mentari', 3.3),
        ('Apotek Gama', 1.6),
        ('Viva Apotek Bluru Kidul', 1.7),
        ('Apotek Nurmi', 4.0),
        ('Apotek Tawang', 3.1)
    ],
    'Apotik Sri Mentari': [
        ('Base (Pondok Mutiara Sidoarjo)', 4.5),
        ('Apotek K24 Jati Sidoarjo', 4.4),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.6),
        ('Apotek Kimia Farma 180 Pahlawan', 3.0),
        ('Apotek Kimia Farma Diponegoro', 1.5),
        ('Forza Apotik', 1.8),
        ('Apotek Morinda', 4.1),
        ('Apotik Tujuh', 3.3),
        ('Apotek Gama', 0.85),
        ('Viva Apotek Bluru Kidul', 2.8),
        ('Apotek Nurmi', 5.3),
        ('Apotek Tawang', 4.1)
    ],
    'Apotek Gama': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.6),
        ('Apotek K24 Jati Sidoarjo', 3.5),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.8),
        ('Apotek Kimia Farma 180 Pahlawan', 2.1),
        ('Apotek Kimia Farma Diponegoro', 0.6),
        ('Forza Apotik', 0.9),
        ('Apotek Morinda', 3.3),
        ('Apotik Tujuh', 1.6),
        ('Apotik Sri Mentari', 0.85),
        ('Viva Apotek Bluru Kidul', 1.9),
        ('Apotek Nurmi', 4.5),
        ('Apotek Tawang', 3.2)
    ],
    'Viva Apotek Bluru Kidul': [
        ('Base (Pondok Mutiara Sidoarjo)', 4.5),
        ('Apotek K24 Jati Sidoarjo', 4.4),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.6),
        ('Apotek Kimia Farma 180 Pahlawan', 3.0),
        ('Apotek Kimia Farma Diponegoro', 2.6),
        ('Forza Apotik', 1.7),
        ('Apotek Morinda', 0.5),
        ('Apotik Tujuh', 1.7),
        ('Apotik Sri Mentari', 2.8),
        ('Apotek Gama', 1.9),
        ('Apotek Nurmi', 2.2),
        ('Apotek Tawang', 2.7)
    ],
    'Apotek Nurmi': [
        ('Base (Pondok Mutiara Sidoarjo)', 6.6),
        ('Apotek K24 Jati Sidoarjo', 6.5),
        ('Apotek K24 Pondok Jati Sidoarjo', 5.8),
        ('Apotek Kimia Farma 180 Pahlawan', 5.1),
        ('Apotek Kimia Farma Diponegoro', 4.8),
        ('Forza Apotik', 3.9),
        ('Apotek Morinda', 1.7),
        ('Apotik Tujuh', 4.0),
        ('Apotik Sri Mentari', 5.3),
        ('Apotek Gama', 4.5),
        ('Viva Apotek Bluru Kidul', 2.2),
        ('Apotek Tawang', 4.3)
    ],
    'Apotek Tawang': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.0),
        ('Apotek K24 Jati Sidoarjo', 2.9),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.2),
        ('Apotek Kimia Farma 180 Pahlawan', 1.9),
        ('Apotek Kimia Farma Diponegoro', 3.6),
        ('Forza Apotik', 2.7),
        ('Apotek Morinda', 2.6),
        ('Apotik Tujuh', 3.1),
        ('Apotik Sri Mentari', 4.1),
        ('Apotek Gama', 3.2),
        ('Viva Apotek Bluru Kidul', 2.7),
        ('Apotek Nurmi', 4.3)
    ]
}

G = nx.Graph()

input_map = input("Silahkan memilih peta (Sekolah / Apotek): ")
if input_map.lower() == "sekolah":
    nodes = nodes_sma
    graph = graph_sma
elif input_map.lower() == "apotek":
    nodes = nodes_apotek
    graph = graph_apotek

for node in nodes:
    G.add_node(node)

for node, neighbors in graph.items():
    for neighbor, distance in neighbors:
        G.add_edge(node, neighbor, weight=distance)

pos = nx.kamada_kawai_layout(G)
plt.figure(figsize=(12, 8))

nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10, font_weight='bold')
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=8)

plt.title("Graf")
plt.show()
