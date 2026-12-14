/* Single, synthetic fixture. Edge order is input order. */
window.FAMILY_DATA = {
  "title": "Bài toán và mô hình hóa đồ thị gia phả",
  "synthetic": true,
  "persons": [
    {
      "id": "P01",
      "name": "Nam",
      "gender": "MALE",
      "x": 240,
      "y": 70
    },
    {
      "id": "P02",
      "name": "Hoa",
      "gender": "FEMALE",
      "x": 640,
      "y": 70
    },
    {
      "id": "P03",
      "name": "Bình",
      "gender": "MALE",
      "x": 240,
      "y": 225
    },
    {
      "id": "P04",
      "name": "Lan",
      "gender": "FEMALE",
      "x": 640,
      "y": 225
    },
    {
      "id": "P05",
      "name": "Mai",
      "gender": "FEMALE",
      "x": 990,
      "y": 225
    },
    {
      "id": "P06",
      "name": "Minh",
      "gender": "MALE",
      "x": 350,
      "y": 395
    },
    {
      "id": "P07",
      "name": "An",
      "gender": "FEMALE",
      "x": 740,
      "y": 395
    },
    {
      "id": "P08",
      "name": "Bảo",
      "gender": "UNKNOWN",
      "x": 350,
      "y": 550
    }
  ],
  "edges": [
    [
      "P01",
      "P03"
    ],
    [
      "P02",
      "P03"
    ],
    [
      "P01",
      "P04"
    ],
    [
      "P02",
      "P04"
    ],
    [
      "P03",
      "P06"
    ],
    [
      "P05",
      "P06"
    ],
    [
      "P04",
      "P07"
    ],
    [
      "P06",
      "P08"
    ]
  ]
};

FAMILY_DATA.persons.forEach(Object.freeze); FAMILY_DATA.edges.forEach(Object.freeze); Object.freeze(FAMILY_DATA.persons); Object.freeze(FAMILY_DATA.edges); Object.freeze(FAMILY_DATA);
