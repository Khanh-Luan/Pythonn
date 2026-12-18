# -*- coding: utf-8 -*-
"""Ngân hàng 6 bài tự luận OOP nhiều ý kèm UML, gợi ý, lời giải mẫu và test tự động."""

# =============================================================================
# BÀI 1: DELIVERY FLEET (BTOOP2.pdf)
# =============================================================================
_P1_STARTER = '''class ServicePolicy:
    def __init__(self, serviceRate: float, fixedFee: float):
        # TODO (ý f): Kiểm tra 0 <= serviceRate <= 1 và fixedFee >= 0
        self.serviceRate = serviceRate
        self.fixedFee = fixedFee

    def calculateServiceFee(self, purchasePrice: float) -> float:
        # TODO (ý f): purchasePrice * serviceRate + fixedFee
        pass


class DeliveryVehicle:
    def __init__(
        self,
        vehicleId: str,
        provider: str,
        maxLoadKg: float,
        purchasePrice: float,
        servicePolicy: ServicePolicy | None = None,
    ):
        # TODO (ý a & f): Kiểm soát maxLoadKg > 0, purchasePrice > 0 và composition ServicePolicy
        self.vehicleId = vehicleId
        self.provider = provider
        self.maxLoadKg = maxLoadKg
        self.purchasePrice = purchasePrice
        self.servicePolicy = servicePolicy

    def calculateTripCost(self, distanceKm: float) -> float:
        # TODO (ý a): Từ chối distanceKm <= 0 (raise ValueError)
        pass

    def calculateServiceFee(self) -> float:
        # TODO (ý f): Ủy quyền hoàn toàn cho servicePolicy
        pass

    def describe(self) -> str:
        # TODO (ý a): In và trả về chuỗi mô tả phương tiện
        pass


class ElectricBike(DeliveryVehicle):
    # TODO (ý b & f): Override calculateTripCost (distanceKm * 900) và describe()
    # Chính sách mặc định gợi ý: ServicePolicy(0.00, 0)
    pass


class CargoVan(DeliveryVehicle):
    # TODO (ý b & f): Override calculateTripCost (distanceKm * 3200 + 40000) và describe()
    # Chính sách mặc định gợi ý: ServicePolicy(0.015, 30000)
    pass


class RefrigeratedTruck(DeliveryVehicle):
    # TODO (ý b & f): Override calculateTripCost (distanceKm * 5500 + maxLoadKg * 25 + 120000)
    # Chính sách mặc định gợi ý: ServicePolicy(0.025, 80000)
    pass


class DeliveryFleet:
    def __init__(self, name: str):
        self.name = name
        self.vehicles = []

    def addVehicle(self, vehicle: DeliveryVehicle):
        # TODO (ý c): Kiểm tra isinstance(vehicle, DeliveryVehicle), lưu đúng object truyền vào
        pass

    def printVehicles(self):
        # TODO (ý c): Duyệt danh sách và gọi describe() (KHÔNG dùng if/elif/type/isinstance)
        pass

    def totalTripCost(self, distanceKm: float) -> float:
        # TODO (ý c): Kiểm tra distanceKm > 0, gọi đa hình calculateTripCost(distanceKm)
        pass

    def findLargestCapacityVehicle(self):
        # TODO (ý c): Trả về xe có maxLoadKg lớn nhất (trùng lấy xe trước, rỗng trả None)
        pass

    def sortVehiclesByTripCost(self, distanceKm: float):
        # TODO (ý e): Sắp xếp tăng dần theo chi phí, ưu tiên maxLoadKg nhỏ hơn, rồi thứ tự ban đầu
        pass

    def findHighestTripCostVehicle(self, distanceKm: float):
        # TODO (ý e): Trả về xe có chi phí chuyến đi cao nhất
        pass

    def monthlyServiceCost(self) -> float:
        # TODO (ý f): Tổng calculateServiceFee() của toàn đội xe
        pass
'''

_P1_SOLUTION = '''class ServicePolicy:
    def __init__(self, serviceRate: float, fixedFee: float):
        self.serviceRate = serviceRate
        self.fixedFee = fixedFee

    @staticmethod
    def _check_num(value, name: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} phải là số hợp lệ.")
        return float(value)

    @property
    def serviceRate(self) -> float:
        return self.__serviceRate

    @serviceRate.setter
    def serviceRate(self, value: float):
        v = self._check_num(value, "serviceRate")
        if not (0 <= v <= 1):
            raise ValueError("serviceRate phải thuộc [0, 1].")
        self.__serviceRate = v

    @property
    def fixedFee(self) -> float:
        return self.__fixedFee

    @fixedFee.setter
    def fixedFee(self, value: float):
        v = self._check_num(value, "fixedFee")
        if v < 0:
            raise ValueError("fixedFee phải >= 0.")
        self.__fixedFee = v

    def calculateServiceFee(self, purchasePrice: float) -> float:
        p = self._check_num(purchasePrice, "purchasePrice")
        if p <= 0:
            raise ValueError("purchasePrice phải > 0.")
        return p * self.__serviceRate + self.__fixedFee


class DeliveryVehicle:
    def __init__(
        self,
        vehicleId: str,
        provider: str,
        maxLoadKg: float,
        purchasePrice: float,
        servicePolicy: ServicePolicy | None = None,
    ):
        self.vehicleId = vehicleId
        self.provider = provider
        self.maxLoadKg = maxLoadKg
        self.purchasePrice = purchasePrice
        if servicePolicy is None:
            self.__servicePolicy = ServicePolicy(0.0, 0.0)
        else:
            self.servicePolicy = servicePolicy

    @staticmethod
    def _validate_positive(value, name: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{name} phải > 0.")
        return float(value)

    @classmethod
    def validateDistance(cls, distanceKm: float) -> float:
        return cls._validate_positive(distanceKm, "distanceKm")

    @property
    def vehicleId(self) -> str:
        return self.__vehicleId

    @vehicleId.setter
    def vehicleId(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("vehicleId không được rỗng.")
        self.__vehicleId = value.strip()

    @property
    def provider(self) -> str:
        return self.__provider

    @provider.setter
    def provider(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("provider không được rỗng.")
        self.__provider = value.strip()

    @property
    def maxLoadKg(self) -> float:
        return self.__maxLoadKg

    @maxLoadKg.setter
    def maxLoadKg(self, value: float):
        self.__maxLoadKg = self._validate_positive(value, "maxLoadKg")

    @property
    def purchasePrice(self) -> float:
        return self.__purchasePrice

    @purchasePrice.setter
    def purchasePrice(self, value: float):
        self.__purchasePrice = self._validate_positive(value, "purchasePrice")

    @property
    def servicePolicy(self) -> ServicePolicy:
        return self.__servicePolicy

    @servicePolicy.setter
    def servicePolicy(self, policy: ServicePolicy):
        if not isinstance(policy, ServicePolicy):
            raise TypeError("servicePolicy phải là đối tượng ServicePolicy.")
        self.__servicePolicy = ServicePolicy(policy.serviceRate, policy.fixedFee)

    def calculateTripCost(self, distanceKm: float) -> float:
        self.validateDistance(distanceKm)
        raise NotImplementedError("Lớp con phải ghi đè calculateTripCost().")

    def calculateServiceFee(self) -> float:
        return self.__servicePolicy.calculateServiceFee(self.__purchasePrice)

    def _baseInfo(self) -> str:
        return (
            f"ID: {self.__vehicleId} | Hãng: {self.__provider} | "
            f"Tải trọng: {self.__maxLoadKg:g} kg | Giá mua: {self.__purchasePrice:,.0f} | "
            f"Phí DV: {self.calculateServiceFee():,.0f}"
        )

    def describe(self) -> str:
        info = f"[DeliveryVehicle] {self._baseInfo()}"
        print(info)
        return info


class ElectricBike(DeliveryVehicle):
    def __init__(
        self,
        vehicleId: str,
        provider: str,
        maxLoadKg: float,
        purchasePrice: float,
        servicePolicy: ServicePolicy | None = None,
    ):
        policy = servicePolicy if servicePolicy is not None else ServicePolicy(0.00, 0)
        super().__init__(vehicleId, provider, maxLoadKg, purchasePrice, policy)

    def calculateTripCost(self, distanceKm: float) -> float:
        d = self.validateDistance(distanceKm)
        return d * 900

    def describe(self) -> str:
        info = f"[ElectricBike] {self._baseInfo()}"
        print(info)
        return info


class CargoVan(DeliveryVehicle):
    def __init__(
        self,
        vehicleId: str,
        provider: str,
        maxLoadKg: float,
        purchasePrice: float,
        servicePolicy: ServicePolicy | None = None,
    ):
        policy = servicePolicy if servicePolicy is not None else ServicePolicy(0.015, 30_000)
        super().__init__(vehicleId, provider, maxLoadKg, purchasePrice, policy)

    def calculateTripCost(self, distanceKm: float) -> float:
        d = self.validateDistance(distanceKm)
        return d * 3_200 + 40_000

    def describe(self) -> str:
        info = f"[CargoVan] {self._baseInfo()}"
        print(info)
        return info


class RefrigeratedTruck(DeliveryVehicle):
    def __init__(
        self,
        vehicleId: str,
        provider: str,
        maxLoadKg: float,
        purchasePrice: float,
        servicePolicy: ServicePolicy | None = None,
    ):
        policy = servicePolicy if servicePolicy is not None else ServicePolicy(0.025, 80_000)
        super().__init__(vehicleId, provider, maxLoadKg, purchasePrice, policy)

    def calculateTripCost(self, distanceKm: float) -> float:
        d = self.validateDistance(distanceKm)
        return d * 5_500 + self.maxLoadKg * 25 + 120_000

    def describe(self) -> str:
        info = f"[RefrigeratedTruck] {self._baseInfo()}"
        print(info)
        return info


class DeliveryFleet:
    def __init__(self, name: str):
        self.name = name
        self.vehicles: list[DeliveryVehicle] = []

    def addVehicle(self, vehicle: DeliveryVehicle):
        if not isinstance(vehicle, DeliveryVehicle):
            raise TypeError("Chỉ thêm được đối tượng DeliveryVehicle hoặc lớp con.")
        self.vehicles.append(vehicle)

    def printVehicles(self):
        print(f"=== Đội xe: {self.name} ===")
        for v in self.vehicles:
            v.describe()

    def totalTripCost(self, distanceKm: float) -> float:
        DeliveryVehicle.validateDistance(distanceKm)
        return sum(v.calculateTripCost(distanceKm) for v in self.vehicles)

    def findLargestCapacityVehicle(self):
        if not self.vehicles:
            return None
        return max(self.vehicles, key=lambda v: v.maxLoadKg)

    def sortVehiclesByTripCost(self, distanceKm: float):
        DeliveryVehicle.validateDistance(distanceKm)
        return sorted(
            self.vehicles,
            key=lambda v: (v.calculateTripCost(distanceKm), v.maxLoadKg),
        )

    def findHighestTripCostVehicle(self, distanceKm: float):
        DeliveryVehicle.validateDistance(distanceKm)
        if not self.vehicles:
            return None
        return max(self.vehicles, key=lambda v: v.calculateTripCost(distanceKm))

    def monthlyServiceCost(self) -> float:
        return sum(v.calculateServiceFee() for v in self.vehicles)
'''

_P1_TESTS = [
    {
        "id": "a",
        "label": "Ý (a) Thiết kế DeliveryVehicle & kiểm soát dữ liệu (> 0)",
        "points": 1.0,
        "code": '''
DeliveryVehicle = ns["DeliveryVehicle"]
ElectricBike = ns["ElectricBike"]
for bad in (0, -10):
    try:
        ElectricBike("V1", "Test", bad, 1000)
        raise AssertionError(f"maxLoadKg={bad} phải bị từ chối (ValueError)")
    except ValueError:
        pass
    try:
        ElectricBike("V1", "Test", 100, bad)
        raise AssertionError(f"purchasePrice={bad} phải bị từ chối (ValueError)")
    except ValueError:
        pass

v = ElectricBike("EB_CHECK", "VinFast", 70, 20_000_000)
assert v.vehicleId == "EB_CHECK" and v.provider == "VinFast"
for bad_d in (0, -5):
    try:
        v.calculateTripCost(bad_d)
        raise AssertionError(f"distanceKm={bad_d} phải bị từ chối (ValueError)")
    except ValueError:
        pass

buf.seek(0); buf.truncate(0)
ret = v.describe()
assert "EB_CHECK" in f"{ret or ''} {buf.getvalue()}"
assert issubclass(ElectricBike, DeliveryVehicle)
''',
    },
    {
        "id": "b",
        "label": "Ý (b) Kế thừa 3 lớp con & override calculateTripCost / describe",
        "points": 2.0,
        "code": '''
DeliveryVehicle = ns["DeliveryVehicle"]
ElectricBike = ns["ElectricBike"]
CargoVan = ns["CargoVan"]
RefrigeratedTruck = ns["RefrigeratedTruck"]
for cls in (ElectricBike, CargoVan, RefrigeratedTruck):
    assert issubclass(cls, DeliveryVehicle)
    assert "calculateTripCost" in cls.__dict__
    assert "describe" in cls.__dict__
eb = ElectricBike("EB1", "VinFast", 80, 20_000_000)
cv = CargoVan("CV1", "Suzuki", 900, 350_000_000)
rt = RefrigeratedTruck("RT1", "Hino", 4000, 1_200_000_000)
assert math.isclose(eb.calculateTripCost(15), 15 * 900)
assert math.isclose(cv.calculateTripCost(15), 15 * 3200 + 40_000)
assert math.isclose(rt.calculateTripCost(15), 15 * 5500 + 4000 * 25 + 120_000)
''',
    },
    {
        "id": "c",
        "label": "Ý (c) DeliveryFleet: addVehicle, printVehicles, totalTripCost, findLargestCapacity",
        "points": 2.0,
        "code": '''
DeliveryFleet = ns["DeliveryFleet"]
ElectricBike = ns["ElectricBike"]
CargoVan = ns["CargoVan"]
fleet = DeliveryFleet("TestFleet")
assert fleet.findLargestCapacityVehicle() is None
try:
    fleet.addVehicle("not_a_vehicle")
    raise AssertionError("addVehicle phải từ chối đối tượng sai kiểu")
except (TypeError, ValueError):
    pass
e1 = ElectricBike("E1", "VF", 100, 20_000_000)
c1 = CargoVan("C1", "SZ", 1200, 300_000_000)
c2 = CargoVan("C2", "TH", 1200, 350_000_000)
for x in (e1, c1, c2):
    fleet.addVehicle(x)
assert fleet.vehicles[0] is e1 and fleet.vehicles[1] is c1
assert fleet.findLargestCapacityVehicle() is c1
assert math.isclose(fleet.totalTripCost(10), e1.calculateTripCost(10) + c1.calculateTripCost(10) + c2.calculateTripCost(10))
try:
    fleet.totalTripCost(0)
    raise AssertionError("totalTripCost phải từ chối distanceKm <= 0")
except ValueError:
    pass
''',
    },
    {
        "id": "d",
        "label": "Ý (d) Đa hình trên 6 phương tiện (cấm isinstance/type trong totalTripCost/printVehicles)",
        "points": 1.5,
        "code": '''
DeliveryFleet = ns["DeliveryFleet"]
ElectricBike = ns["ElectricBike"]
CargoVan = ns["CargoVan"]
RefrigeratedTruck = ns["RefrigeratedTruck"]
tree = ast.parse(user_code)
for node in tree.body:
    if isinstance(node, ast.ClassDef) and node.name == "DeliveryFleet":
        for item in node.body:
            if isinstance(item, ast.FunctionDef) and item.name in ("totalTripCost", "printVehicles"):
                for sub in ast.walk(item):
                    if isinstance(sub, ast.Name) and sub.id in ("isinstance", "type"):
                        raise AssertionError(f"DeliveryFleet.{item.name} không được dùng {sub.id}()!")
fleet = DeliveryFleet("Team 6")
items = [
    ElectricBike("EB1", "VF", 80, 20_000_000),
    ElectricBike("EB2", "YD", 60, 18_000_000),
    CargoVan("CV1", "SZ", 800, 350_000_000),
    CargoVan("CV2", "TH", 1000, 420_000_000),
    RefrigeratedTruck("RT1", "HN", 3500, 1_200_000_000),
    RefrigeratedTruck("RT2", "IS", 5000, 1_500_000_000),
]
for it in items:
    fleet.addVehicle(it)
buf.seek(0); buf.truncate(0)
fleet.printVehicles()
out = buf.getvalue()
for vid in ("EB1", "EB2", "CV1", "CV2", "RT1", "RT2"):
    assert vid in out
assert math.isclose(fleet.totalTripCost(25), sum(x.calculateTripCost(25) for x in items))
''',
    },
    {
        "id": "e",
        "label": "Ý (e) Sắp xếp chi phí tăng dần (tie-break maxLoadKg nhỏ hơn) & xe max",
        "points": 1.5,
        "code": '''
DeliveryFleet = ns["DeliveryFleet"]
ElectricBike = ns["ElectricBike"]
CargoVan = ns["CargoVan"]
RefrigeratedTruck = ns["RefrigeratedTruck"]
fleet = DeliveryFleet("SortFleet")
eb1 = ElectricBike("EB1", "VF", 90, 20_000_000)
eb2 = ElectricBike("EB2", "YD", 60, 18_000_000)
eb3 = ElectricBike("EB3", "DT", 90, 19_000_000)
cv1 = CargoVan("CV1", "SZ", 1000, 350_000_000)
cv2 = CargoVan("CV2", "TH", 800, 320_000_000)
rt1 = RefrigeratedTruck("RT1", "HN", 3000, 1_200_000_000)
for x in (rt1, eb1, cv1, eb2, cv2, eb3):
    fleet.addVehicle(x)
ids = [v.vehicleId for v in fleet.sortVehiclesByTripCost(20)]
assert ids == ["EB2", "EB1", "EB3", "CV2", "CV1", "RT1"], f"Sai thứ tự: {ids}"
assert fleet.findHighestTripCostVehicle(20) is rt1
assert fleet.findLargestCapacityVehicle() is rt1
''',
    },
    {
        "id": "f",
        "label": "Ý (f) ServicePolicy (Composition), monthlyServiceCost & đổi policy runtime",
        "points": 2.0,
        "code": '''
ServicePolicy = ns["ServicePolicy"]
DeliveryFleet = ns["DeliveryFleet"]
ElectricBike = ns["ElectricBike"]
CargoVan = ns["CargoVan"]
RefrigeratedTruck = ns["RefrigeratedTruck"]
for bad_rate in (-0.1, 1.2):
    try:
        ServicePolicy(bad_rate, 0)
        raise AssertionError("serviceRate ngoài [0, 1] phải báo ValueError")
    except ValueError:
        pass
sp = ServicePolicy(0.02, 50_000)
assert math.isclose(sp.calculateServiceFee(1_000_000), 70_000)
eb = ElectricBike("EB1", "VF", 80, 10_000_000)
cv = CargoVan("CV1", "SZ", 800, 200_000_000)
rt = RefrigeratedTruck("RT1", "HN", 3000, 1_000_000_000)
assert math.isclose(eb.calculateServiceFee(), 0)
assert math.isclose(cv.calculateServiceFee(), 200_000_000 * 0.015 + 30_000)
assert math.isclose(rt.calculateServiceFee(), 1_000_000_000 * 0.025 + 80_000)
fleet = DeliveryFleet("PolicyFleet")
for x in (eb, cv, rt):
    fleet.addVehicle(x)
old_total = fleet.monthlyServiceCost()
tmpl = ServicePolicy(0.01, 20_000)
eb.servicePolicy = tmpl
tmpl.serviceRate = 0.99
assert math.isclose(eb.calculateServiceFee(), 10_000_000 * 0.01 + 20_000)
assert math.isclose(fleet.monthlyServiceCost(), old_total + (10_000_000 * 0.01 + 20_000))
''',
    },
]

# =============================================================================
# BÀI 2: BẤT ĐỘNG SẢN (BAITAPHDT.docx Câu 3)
# =============================================================================
_P2_STARTER = '''from abc import ABC, abstractmethod


class PhiKinhDoanh(ABC):
    @abstractmethod
    def tinh_phi_kinh_doanh(self) -> float:
        pass


class BatDongSan(ABC):
    def __init__(self, ma_so: str, chieu_dai: float, chieu_rong: float):
        self.ma_so = ma_so
        self.chieu_dai = chieu_dai
        self.chieu_rong = chieu_rong

    def tinh_dien_tich(self) -> float:
        return self.chieu_dai * self.chieu_rong

    @abstractmethod
    def tinh_gia_tri(self) -> float:
        pass

    @abstractmethod
    def mo_ta(self) -> str:
        pass


class DatTrong(BatDongSan):
    # TODO (ý a): giá trị = diện tích * 30_000_000
    pass


class NhaO(BatDongSan):
    # TODO (ý a): thêm so_lau; giá trị = diện tích * 60_000_000 + so_lau * 100_000_000
    pass


class KhachSan(BatDongSan, PhiKinhDoanh):
    # TODO (ý a & b): thêm so_sao; giá trị = diện tích * 70_000_000 + so_sao * 50_000_000
    # Phí kinh doanh = chieu_rong * 10_000
    pass


class BietThu(BatDongSan, PhiKinhDoanh):
    # TODO (ý a & b): giá trị = diện tích * 100_000_000; phí kinh doanh = chieu_rong * 5_000
    pass


class CongTyBDS:
    def __init__(self, ten_cong_ty: str = "ABC"):
        self.ten_cong_ty = ten_cong_ty
        self.ds_bds = []

    def them_bds(self, bds: BatDongSan):
        pass

    def dem_theo_loai(self) -> dict:
        pass

    def loc_dien_tich_lon_hon(self, nguong: float = 1000) -> list:
        pass

    def tong_phi_kinh_doanh(self) -> float:
        pass
'''

_P2_SOLUTION = '''from abc import ABC, abstractmethod


class PhiKinhDoanh(ABC):
    @abstractmethod
    def tinh_phi_kinh_doanh(self) -> float:
        pass


class BatDongSan(ABC):
    def __init__(self, ma_so: str, chieu_dai: float, chieu_rong: float):
        if not ma_so or chieu_dai <= 0 or chieu_rong <= 0:
            raise ValueError("Mã số khác rỗng và kích thước phải > 0.")
        self.ma_so = ma_so.strip()
        self.chieu_dai = float(chieu_dai)
        self.chieu_rong = float(chieu_rong)

    def tinh_dien_tich(self) -> float:
        return self.chieu_dai * self.chieu_rong

    @abstractmethod
    def tinh_gia_tri(self) -> float:
        pass

    def mo_ta(self) -> str:
        return (
            f"[{type(self).__name__}] Mã: {self.ma_so} | "
            f"KT: {self.chieu_dai:g}x{self.chieu_rong:g} | Giá trị: {self.tinh_gia_tri():,.0f}"
        )


class DatTrong(BatDongSan):
    def tinh_gia_tri(self) -> float:
        return self.tinh_dien_tich() * 30_000_000


class NhaO(BatDongSan):
    def __init__(self, ma_so: str, chieu_dai: float, chieu_rong: float, so_lau: int):
        super().__init__(ma_so, chieu_dai, chieu_rong)
        self.so_lau = int(so_lau)

    def tinh_gia_tri(self) -> float:
        return self.tinh_dien_tich() * 60_000_000 + self.so_lau * 100_000_000

    def mo_ta(self) -> str:
        return f"{super().mo_ta()} | Số lầu: {self.so_lau}"


class KhachSan(BatDongSan, PhiKinhDoanh):
    def __init__(self, ma_so: str, chieu_dai: float, chieu_rong: float, so_sao: int):
        super().__init__(ma_so, chieu_dai, chieu_rong)
        self.so_sao = int(so_sao)

    def tinh_gia_tri(self) -> float:
        return self.tinh_dien_tich() * 70_000_000 + self.so_sao * 50_000_000

    def tinh_phi_kinh_doanh(self) -> float:
        return self.chieu_rong * 10_000

    def mo_ta(self) -> str:
        return f"{super().mo_ta()} | Số sao: {self.so_sao}"


class BietThu(BatDongSan, PhiKinhDoanh):
    def tinh_gia_tri(self) -> float:
        return self.tinh_dien_tich() * 100_000_000

    def tinh_phi_kinh_doanh(self) -> float:
        return self.chieu_rong * 5_000


class CongTyBDS:
    def __init__(self, ten_cong_ty: str = "ABC"):
        self.ten_cong_ty = ten_cong_ty
        self.ds_bds: list[BatDongSan] = []

    def them_bds(self, bds: BatDongSan):
        if not isinstance(bds, BatDongSan):
            raise TypeError("Đối tượng phải thuộc BatDongSan.")
        self.ds_bds.append(bds)

    def dem_theo_loai(self) -> dict:
        kq = {"DatTrong": 0, "NhaO": 0, "KhachSan": 0, "BietThu": 0}
        for b in self.ds_bds:
            t = type(b).__name__
            if t in kq:
                kq[t] += 1
        return kq

    def loc_dien_tich_lon_hon(self, nguong: float = 1000) -> list:
        return [b for b in self.ds_bds if b.tinh_dien_tich() > nguong]

    def tong_phi_kinh_doanh(self) -> float:
        return sum(b.tinh_phi_kinh_doanh() for b in self.ds_bds if isinstance(b, PhiKinhDoanh))
'''

_P2_TESTS = [
    {
        "id": "a",
        "label": "Ý (a) Lớp trừu tượng BatDongSan & 4 lớp con",
        "points": 2.5,
        "code": '''
BatDongSan, DatTrong, NhaO, KhachSan, BietThu = ns["BatDongSan"], ns["DatTrong"], ns["NhaO"], ns["KhachSan"], ns["BietThu"]
try:
    BatDongSan("X", 10, 10)
    raise AssertionError("BatDongSan phải là ABC không thể khởi tạo trực tiếp")
except TypeError:
    pass
assert math.isclose(DatTrong("DT1", 50, 30).tinh_gia_tri(), 1500 * 30_000_000)
assert math.isclose(NhaO("NO1", 10, 20, 3).tinh_gia_tri(), 200 * 60_000_000 + 3 * 100_000_000)
assert math.isclose(KhachSan("KS1", 40, 30, 5).tinh_gia_tri(), 1200 * 70_000_000 + 5 * 50_000_000)
assert math.isclose(BietThu("BT1", 20, 25).tinh_gia_tri(), 500 * 100_000_000)
''',
    },
    {
        "id": "b",
        "label": "Ý (b) Giao diện PhiKinhDoanh cho KhachSan & BietThu",
        "points": 2.0,
        "code": '''
PhiKinhDoanh = ns["PhiKinhDoanh"]
DatTrong, NhaO, KhachSan, BietThu = ns["DatTrong"], ns["NhaO"], ns["KhachSan"], ns["BietThu"]
assert issubclass(KhachSan, PhiKinhDoanh) and issubclass(BietThu, PhiKinhDoanh)
assert not issubclass(DatTrong, PhiKinhDoanh) and not issubclass(NhaO, PhiKinhDoanh)
assert math.isclose(KhachSan("KS1", 40, 30, 5).tinh_phi_kinh_doanh(), 300_000)
assert math.isclose(BietThu("BT1", 20, 25).tinh_phi_kinh_doanh(), 125_000)
''',
    },
    {
        "id": "c",
        "label": "Ý (c) CongTyBDS.them_bds kiểm tra kiểu BatDongSan",
        "points": 1.5,
        "code": '''
ct = ns["CongTyBDS"]("ABC")
try:
    ct.them_bds("invalid")
    raise AssertionError("them_bds phải từ chối sai kiểu")
except (TypeError, ValueError):
    pass
ct.them_bds(ns["DatTrong"]("DT1", 10, 10))
assert len(ct.ds_bds) == 1
''',
    },
    {
        "id": "d",
        "label": "Ý (d) Đếm số lượng từng loại & lọc diện tích > 1000",
        "points": 2.0,
        "code": '''
ct = ns["CongTyBDS"]("ABC")
for x in (ns["DatTrong"]("DT1", 50, 30), ns["NhaO"]("NO1", 10, 20, 2), ns["KhachSan"]("KS1", 40, 30, 4), ns["BietThu"]("BT1", 20, 25)):
    ct.them_bds(x)
dem = ct.dem_theo_loai()
assert dem["DatTrong"] == 1 and dem["NhaO"] == 1 and dem["KhachSan"] == 1 and dem["BietThu"] == 1
assert {b.ma_so for b in ct.loc_dien_tich_lon_hon(1000)} == {"DT1", "KS1"}
''',
    },
    {
        "id": "e",
        "label": "Ý (e) Tính tổng phí kinh doanh thu được",
        "points": 2.0,
        "code": '''
ct = ns["CongTyBDS"]("ABC")
for x in (ns["DatTrong"]("DT1", 50, 30), ns["NhaO"]("NO1", 10, 20, 2), ns["KhachSan"]("KS1", 40, 30, 4), ns["BietThu"]("BT1", 20, 25)):
    ct.them_bds(x)
assert math.isclose(ct.tong_phi_kinh_doanh(), 425_000)
''',
    },
]

# =============================================================================
# BÀI 3: QUẢN LÝ WARD (BAITAPHDT.docx Câu 1 & Python_OOP.pdf Ex 2)
# =============================================================================
_P3_STARTER = '''from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name: str, yob: int):
        self._name = name
        self._yob = yob

    def get_yob(self) -> int:
        return self._yob

    @abstractmethod
    def describe(self):
        pass


class Student(Person):
    # TODO (ý a): thêm thuộc tính grade (str) và cài đặt describe()
    pass


class Teacher(Person):
    # TODO (ý a): thêm thuộc tính subject (str) và cài đặt describe()
    pass


class Doctor(Person):
    # TODO (ý a): thêm thuộc tính specialist (str) và cài đặt describe()
    pass


class Ward:
    def __init__(self, name: str):
        self.__name = name
        self.__listPeople = []

    def addPerson(self, person: Person):
        # TODO (ý b): thêm person vào __listPeople
        pass

    def describe(self):
        # TODO (ý b): in tên Ward và gọi describe() của từng người
        pass

    def countDoctor(self) -> int:
        # TODO (ý c): đếm số Doctor trong ward
        pass

    def sortAge(self):
        # TODO (ý d): sắp xếp __listPeople theo tuổi tăng dần (năm sinh giảm dần)
        pass

    def aveTeacherYearOfBirth(self) -> float:
        # TODO (ý e): tính trung bình năm sinh của các Teacher
        pass
'''

_P3_SOLUTION = '''from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name: str, yob: int):
        self._name = name
        self._yob = int(yob)

    def get_yob(self) -> int:
        return self._yob

    @abstractmethod
    def describe(self):
        pass


class Student(Person):
    def __init__(self, name: str, yob: int, grade: str):
        super().__init__(name, yob)
        self.__grade = grade

    def describe(self):
        print(f"Student - Name: {self._name} - YoB: {self._yob} - Grade: {self.__grade}")


class Teacher(Person):
    def __init__(self, name: str, yob: int, subject: str):
        super().__init__(name, yob)
        self.__subject = subject

    def describe(self):
        print(f"Teacher - Name: {self._name} - YoB: {self._yob} - Subject: {self.__subject}")


class Doctor(Person):
    def __init__(self, name: str, yob: int, specialist: str):
        super().__init__(name, yob)
        self.__specialist = specialist

    def describe(self):
        print(f"Doctor - Name: {self._name} - YoB: {self._yob} - Specialist: {self.__specialist}")


class Ward:
    def __init__(self, name: str):
        self.__name = name
        self.__listPeople: list[Person] = []

    def addPerson(self, person: Person):
        if not isinstance(person, Person):
            raise TypeError("person phải thuộc lớp Person.")
        self.__listPeople.append(person)

    def describe(self):
        print(f"Ward Name: {self.__name}")
        for p in self.__listPeople:
            p.describe()

    def countDoctor(self) -> int:
        return sum(1 for p in self.__listPeople if isinstance(p, Doctor))

    def sortAge(self):
        self.__listPeople.sort(key=lambda p: p.get_yob(), reverse=True)

    def aveTeacherYearOfBirth(self) -> float:
        teachers = [p.get_yob() for p in self.__listPeople if isinstance(p, Teacher)]
        if not teachers:
            return 0.0
        return sum(teachers) / len(teachers)
'''

_P3_TESTS = [
    {
        "id": "a",
        "label": "Ý (a) Thiết kế Person(ABC), Student, Teacher, Doctor & describe()",
        "points": 2.0,
        "code": '''
Person, Student, Teacher, Doctor = ns["Person"], ns["Student"], ns["Teacher"], ns["Doctor"]
assert issubclass(Student, Person) and issubclass(Teacher, Person) and issubclass(Doctor, Person)
s = Student("studentA", 2010, "7")
t = Teacher("teacherA", 1969, "Math")
d = Doctor("doctorA", 1945, "Endocrinologists")
buf.seek(0); buf.truncate(0)
s.describe(); t.describe(); d.describe()
out = buf.getvalue()
assert "studentA" in out and "teacherA" in out and "doctorA" in out
''',
    },
    {
        "id": "b",
        "label": "Ý (b) Ward.addPerson & Ward.describe() hiển thị tên Ward và danh sách",
        "points": 2.0,
        "code": '''
w = ns["Ward"]("Ward1")
w.addPerson(ns["Student"]("sA", 2010, "7"))
w.addPerson(ns["Teacher"]("tA", 1969, "Math"))
w.addPerson(ns["Doctor"]("dA", 1945, "Cardio"))
buf.seek(0); buf.truncate(0)
w.describe()
out = buf.getvalue()
assert "Ward1" in out and "sA" in out and "tA" in out and "dA" in out
''',
    },
    {
        "id": "c",
        "label": "Ý (c) Ward.countDoctor() đếm chính xác số bác sĩ",
        "points": 2.0,
        "code": '''
w = ns["Ward"]("W")
w.addPerson(ns["Student"]("sA", 2010, "7"))
w.addPerson(ns["Teacher"]("tA", 1969, "Math"))
w.addPerson(ns["Doctor"]("d1", 1945, "A"))
w.addPerson(ns["Doctor"]("d2", 1975, "B"))
assert w.countDoctor() == 2
''',
    },
    {
        "id": "d",
        "label": "Ý (d) Ward.sortAge() sắp xếp theo tuổi tăng dần (năm sinh giảm dần)",
        "points": 2.0,
        "code": '''
w = ns["Ward"]("W")
w.addPerson(ns["Doctor"]("Old", 1945, "A"))
w.addPerson(ns["Student"]("Young", 2010, "7"))
w.addPerson(ns["Teacher"]("Mid", 1980, "IT"))
w.sortAge()
buf.seek(0); buf.truncate(0)
w.describe()
lines = [ln for ln in buf.getvalue().splitlines() if "YoB" in ln or "19" in ln or "20" in ln]
joined = "\\n".join(lines)
assert joined.find("2010") < joined.find("1980") < joined.find("1945")
''',
    },
    {
        "id": "e",
        "label": "Ý (e) Ward.aveTeacherYearOfBirth() tính trung bình năm sinh giáo viên",
        "points": 2.0,
        "code": '''
w = ns["Ward"]("W")
w.addPerson(ns["Student"]("sA", 2010, "7"))
w.addPerson(ns["Teacher"]("t1", 1969, "Math"))
w.addPerson(ns["Teacher"]("t2", 1995, "History"))
assert math.isclose(w.aveTeacherYearOfBirth(), 1982.0)
''',
    },
]

# =============================================================================
# BÀI 4: QUẢN LÝ NHÂN VIÊN & ĐỊA CHỈ (BAITAPHDT.docx Câu 2)
# =============================================================================
_P4_STARTER = '''from abc import ABC, abstractmethod
import datetime as dt


class DiaChi:
    def __init__(self, soNha: str, tenDuong: str, tenQuan: str, city: str):
        self.soNha = soNha
        self.tenDuong = tenDuong
        self.tenQuan = tenQuan
        self.city = city


class NhanVien(ABC):
    def __init__(self, hoTen: str, ngaySinh: dt.date, diaChi: DiaChi):
        self.hoTen = hoTen
        self.ngaySinh = ngaySinh
        self.diaChi = diaChi

    @abstractmethod
    def tinhLuong(self) -> float:
        pass

    def inThongTin(self):
        pass


class NhanVienSanXuat(NhanVien):
    # TODO (ý b): luongCB, soSP; tinhLuong() = luongCB + soSP * 5000
    pass


class NhanVienVanPhong(NhanVien):
    # TODO (ý c): soNgayLamViec; tinhLuong() = soNgayLamViec * 100000
    pass


class CongTy:
    def __init__(self):
        self.ds_sx = []
        self.ds_vp = []

    def them_san_xuat(self, nv: NhanVienSanXuat):
        pass

    def them_van_phong(self, nv: NhanVienVanPhong):
        pass

    def tong_luong_toan_cong_ty(self) -> float:
        pass

    def tim_luong_cao_nhat(self):
        pass
'''

_P4_SOLUTION = '''from abc import ABC, abstractmethod
import datetime as dt


class DiaChi:
    def __init__(self, soNha: str, tenDuong: str, tenQuan: str, city: str):
        self.soNha = soNha
        self.tenDuong = tenDuong
        self.tenQuan = tenQuan
        self.city = city

    def __str__(self) -> str:
        return f"{self.soNha} {self.tenDuong}, {self.tenQuan}, {self.city}"


class NhanVien(ABC):
    def __init__(self, hoTen: str, ngaySinh: dt.date, diaChi: DiaChi):
        self.hoTen = hoTen
        self.ngaySinh = ngaySinh
        self.diaChi = diaChi

    def describe(self) -> str:
        ns_str = self.ngaySinh.strftime("%d/%m/%Y") if hasattr(self.ngaySinh, "strftime") else str(self.ngaySinh)
        return f"{self.hoTen} | {ns_str} | {self.diaChi}"

    @abstractmethod
    def tinhLuong(self) -> float:
        pass

    def inThongTin(self):
        print(f"{self.describe()} | Lương: {self.tinhLuong():,.0f}")


class NhanVienSanXuat(NhanVien):
    def __init__(self, hoTen: str, ngaySinh: dt.date, diaChi: DiaChi, luongCB: float, soSP: int):
        if luongCB < 0 or soSP < 0:
            raise ValueError("Lương căn bản và số sản phẩm phải >= 0.")
        super().__init__(hoTen, ngaySinh, diaChi)
        self.luongCB = float(luongCB)
        self.soSP = int(soSP)

    def tinhLuong(self) -> float:
        return self.luongCB + self.soSP * 5000


class NhanVienVanPhong(NhanVien):
    def __init__(self, hoTen: str, ngaySinh: dt.date, diaChi: DiaChi, soNgayLamViec: int):
        if soNgayLamViec < 0:
            raise ValueError("Số ngày làm việc phải >= 0.")
        super().__init__(hoTen, ngaySinh, diaChi)
        self.soNgayLamViec = int(soNgayLamViec)

    def tinhLuong(self) -> float:
        return self.soNgayLamViec * 100_000


class CongTy:
    def __init__(self):
        self.ds_sx: list[NhanVienSanXuat] = []
        self.ds_vp: list[NhanVienVanPhong] = []

    def them_san_xuat(self, nv: NhanVienSanXuat):
        if not isinstance(nv, NhanVienSanXuat):
            raise TypeError("Phải là NhanVienSanXuat.")
        self.ds_sx.append(nv)

    def them_van_phong(self, nv: NhanVienVanPhong):
        if not isinstance(nv, NhanVienVanPhong):
            raise TypeError("Phải là NhanVienVanPhong.")
        self.ds_vp.append(nv)

    def tong_luong_toan_cong_ty(self) -> float:
        return sum(nv.tinhLuong() for nv in (self.ds_sx + self.ds_vp))

    def tim_luong_cao_nhat(self):
        tat_ca = self.ds_sx + self.ds_vp
        if not tat_ca:
            return None
        return max(tat_ca, key=lambda nv: nv.tinhLuong())
'''

_P4_TESTS = [
    {
        "id": "a",
        "label": "Ý (a) Lớp DiaChi (Has-a) và lớp trừu tượng NhanVien",
        "points": 2.0,
        "code": '''
import datetime as dt
dc = ns["DiaChi"]("17A", "TranPhu", "Quan9", "TPHCM")
assert dc.soNha == "17A" and dc.city == "TPHCM"
try:
    ns["NhanVien"]("A", dt.date(2000, 1, 1), dc)
    raise AssertionError("NhanVien phải là ABC không khởi tạo trực tiếp")
except TypeError:
    pass
''',
    },
    {
        "id": "b",
        "label": "Ý (b) NhanVienSanXuat tính lương = luongCB + soSP * 5000",
        "points": 2.0,
        "code": '''
import datetime as dt
dc = ns["DiaChi"]("1", "A", "Q1", "HCM")
nv = ns["NhanVienSanXuat"]("An", dt.date(2000, 5, 1), dc, 6_000_000, 120)
assert isinstance(nv, ns["NhanVien"])
assert math.isclose(nv.tinhLuong(), 6_600_000)
''',
    },
    {
        "id": "c",
        "label": "Ý (c) NhanVienVanPhong tính lương = soNgayLamViec * 100000",
        "points": 2.0,
        "code": '''
import datetime as dt
dc = ns["DiaChi"]("2", "B", "Q3", "HCM")
nv = ns["NhanVienVanPhong"]("Binh", dt.date(1999, 11, 20), dc, 24)
assert isinstance(nv, ns["NhanVien"])
assert math.isclose(nv.tinhLuong(), 2_400_000)
''',
    },
    {
        "id": "d",
        "label": "Ý (d) inThongTin() hiển thị đầy đủ họ tên và lương",
        "points": 2.0,
        "code": '''
import datetime as dt
dc = ns["DiaChi"]("2", "B", "Q3", "HCM")
nv = ns["NhanVienVanPhong"]("Tran Binh", dt.date(1999, 11, 20), dc, 24)
buf.seek(0); buf.truncate(0)
nv.inThongTin()
assert "Tran Binh" in buf.getvalue()
''',
    },
    {
        "id": "e",
        "label": "Ý (e) CongTy quản lý 2 danh sách, tính tổng lương & tìm lương cao nhất",
        "points": 2.0,
        "code": '''
import datetime as dt
ct = ns["CongTy"]()
dc = ns["DiaChi"]("1", "A", "Q1", "HCM")
sx = ns["NhanVienSanXuat"]("SX1", dt.date(2000, 1, 1), dc, 5_000_000, 100)
vp = ns["NhanVienVanPhong"]("VP1", dt.date(2001, 2, 2), dc, 20)
ct.them_san_xuat(sx)
ct.them_van_phong(vp)
assert math.isclose(ct.tong_luong_toan_cong_ty(), 7_500_000)
assert ct.tim_luong_cao_nhat() is sx
''',
    },
]

# =============================================================================
# BÀI 5: QUẢN LÝ GIAO DỊCH VÀNG & TIỀN TỆ (w08-w09-c06_class_HW Câu 7)
# =============================================================================
_P5_STARTER = '''class GiaoDich:
    def __init__(self, ma_gd: str, ngay_gd: str, don_gia: float, so_luong: float, loai: str):
        self.ma_gd = ma_gd
        self.ngay_gd = ngay_gd
        self.don_gia = float(don_gia)
        self.so_luong = float(so_luong)
        self.loai = loai

    def tinh_thanh_tien(self) -> float:
        # TODO (ý a): so_luong * don_gia
        pass


class GiaoDichTienTe(GiaoDich):
    def __init__(self, ma_gd: str, ngay_gd: str, ty_gia: float, so_luong: float, loai_tien: str, loai_gd: str):
        # TODO (ý b): kế thừa GiaoDich, thêm loai_gd ('mua' hoặc 'bán')
        pass

    def tinh_thanh_tien(self) -> float:
        # TODO (ý b): 'mua' -> so_luong * ty_gia; 'bán' -> (so_luong * ty_gia) * 1.05
        pass

    def tinh_loi_nhuan(self) -> float:
        # TODO (ý e): phần chênh lệch 5% nếu là giao dịch 'bán', ngược lại 0
        pass


class QuanLyGiaoDich:
    def __init__(self):
        self.ds_gd = []

    def them_giao_dich(self, gd: GiaoDich):
        pass

    def tong_so_luong_tung_loai(self) -> dict:
        # TODO (ý c): trả về {"vang": ..., "tien_te": ...}
        pass

    def tong_thanh_tien_tung_loai(self) -> dict:
        # TODO (ý d): trả về {"vang": ..., "tien_te": ...}
        pass

    def loi_nhuan_theo_ngay(self) -> dict:
        # TODO (ý e): trả về dict {ngay_gd: tong_loi_nhuan}
        pass
'''

_P5_SOLUTION = '''class GiaoDich:
    def __init__(self, ma_gd: str, ngay_gd: str, don_gia: float, so_luong: float, loai: str):
        self.ma_gd = ma_gd
        self.ngay_gd = ngay_gd
        self.don_gia = float(don_gia)
        self.so_luong = float(so_luong)
        self.loai = loai

    def tinh_thanh_tien(self) -> float:
        return self.so_luong * self.don_gia

    def tinh_loi_nhuan(self) -> float:
        return 0.0


class GiaoDichTienTe(GiaoDich):
    def __init__(self, ma_gd: str, ngay_gd: str, ty_gia: float, so_luong: float, loai_tien: str, loai_gd: str):
        super().__init__(ma_gd, ngay_gd, ty_gia, so_luong, loai_tien.upper())
        norm = loai_gd.strip().lower()
        self.loai_gd = "bán" if norm in ("bán", "ban") else "mua"

    def tinh_thanh_tien(self) -> float:
        goc = super().tinh_thanh_tien()
        return goc * 1.05 if self.loai_gd == "bán" else goc

    def tinh_loi_nhuan(self) -> float:
        return super().tinh_thanh_tien() * 0.05 if self.loai_gd == "bán" else 0.0


class QuanLyGiaoDich:
    def __init__(self):
        self.ds_gd: list[GiaoDich] = []

    def them_giao_dich(self, gd: GiaoDich):
        if not isinstance(gd, GiaoDich):
            raise TypeError("Phải là GiaoDich.")
        self.ds_gd.append(gd)

    def tong_so_luong_tung_loai(self) -> dict:
        vang = 0.0
        tien = 0.0
        for gd in self.ds_gd:
            if isinstance(gd, GiaoDichTienTe):
                tien += gd.so_luong
            else:
                vang += gd.so_luong
        return {"vang": vang, "tien_te": tien}

    def tong_thanh_tien_tung_loai(self) -> dict:
        vang = 0.0
        tien = 0.0
        for gd in self.ds_gd:
            if isinstance(gd, GiaoDichTienTe):
                tien += gd.tinh_thanh_tien()
            else:
                vang += gd.tinh_thanh_tien()
        return {"vang": vang, "tien_te": tien}

    def loi_nhuan_theo_ngay(self) -> dict:
        kq: dict[str, float] = {}
        for gd in self.ds_gd:
            kq[gd.ngay_gd] = kq.get(gd.ngay_gd, 0.0) + gd.tinh_loi_nhuan()
        return kq
'''

_P5_TESTS = [
    {
        "id": "a",
        "label": "Ý (a) Lớp GiaoDich (vàng) & tính thành tiền",
        "points": 2.0,
        "code": '''
g1 = ns["GiaoDich"]("G1", "10/12/2026", 8_000_000, 2, "9999")
assert math.isclose(g1.tinh_thanh_tien(), 16_000_000)
''',
    },
    {
        "id": "b",
        "label": "Ý (b) GiaoDichTienTe kế thừa GiaoDich (mua = 1.0, bán = 1.05)",
        "points": 2.5,
        "code": '''
GiaoDich, GiaoDichTienTe = ns["GiaoDich"], ns["GiaoDichTienTe"]
assert issubclass(GiaoDichTienTe, GiaoDich)
mua = GiaoDichTienTe("T1", "10/12/2026", 25_000, 100, "USD", "mua")
ban = GiaoDichTienTe("T2", "10/12/2026", 27_000, 100, "EUR", "bán")
assert math.isclose(mua.tinh_thanh_tien(), 2_500_000)
assert math.isclose(ban.tinh_thanh_tien(), 2_835_000)
''',
    },
    {
        "id": "c",
        "label": "Ý (c) Tổng số lượng từng loại (lưu ý kiểm tra GiaoDichTienTe trước)",
        "points": 1.5,
        "code": '''
ql = ns["QuanLyGiaoDich"]()
ql.them_giao_dich(ns["GiaoDich"]("G1", "10/12", 8_000_000, 3, "24k"))
ql.them_giao_dich(ns["GiaoDichTienTe"]("T1", "10/12", 25_000, 100, "USD", "mua"))
sl = ql.tong_so_luong_tung_loai()
assert math.isclose(sl["vang"], 3) and math.isclose(sl["tien_te"], 100)
''',
    },
    {
        "id": "d",
        "label": "Ý (d) Tổng thành tiền từng loại",
        "points": 2.0,
        "code": '''
ql = ns["QuanLyGiaoDich"]()
ql.them_giao_dich(ns["GiaoDich"]("G1", "10/12", 5_000_000, 2, "18k"))
ql.them_giao_dich(ns["GiaoDichTienTe"]("T1", "10/12", 20_000, 100, "USD", "bán"))
tt = ql.tong_thanh_tien_tung_loai()
assert math.isclose(tt["vang"], 10_000_000) and math.isclose(tt["tien_te"], 2_100_000)
''',
    },
    {
        "id": "e",
        "label": "Ý (e) Tính lợi nhuận theo ngày (chênh lệch 5% khi bán ngoại tệ)",
        "points": 2.0,
        "code": '''
ql = ns["QuanLyGiaoDich"]()
ql.them_giao_dich(ns["GiaoDich"]("G1", "10/12", 5_000_000, 2, "18k"))
ql.them_giao_dich(ns["GiaoDichTienTe"]("T1", "10/12", 20_000, 100, "USD", "bán"))
ql.them_giao_dich(ns["GiaoDichTienTe"]("T2", "11/12", 16_000, 200, "AUD", "bán"))
ln = ql.loi_nhuan_theo_ngay()
assert math.isclose(ln["10/12"], 100_000) and math.isclose(ln["11/12"], 160_000)
''',
    },
]

# =============================================================================
# BÀI 6: STACK, QUEUE & VECTOR MAGIC METHODS (Python_OOP.pdf Ex 3-4)
# =============================================================================
_P6_STARTER = '''import math


class MyStack:
    def __init__(self, capacity: int):
        # TODO (ý a): lưu __capacity (> 0) và danh sách __stack rỗng
        pass

    def isEmpty(self) -> bool:
        pass

    def isFull(self) -> bool:
        pass

    def push(self, value):
        # TODO (ý b): nếu đầy thì raise OverflowError("Overflow")
        pass

    def pop(self):
        # TODO (ý b): nếu rỗng thì raise IndexError("Underflow")
        pass

    def top(self):
        # TODO (ý b): trả về phần tử đỉnh không xóa (rỗng trả None)
        pass


class MyQueue:
    def __init__(self, capacity: int):
        # TODO (ý c): lưu __capacity (> 0) và danh sách __queue rỗng
        pass

    def isEmpty(self) -> bool:
        pass

    def isFull(self) -> bool:
        pass

    def enqueue(self, value):
        # TODO (ý c): nếu đầy thì raise OverflowError("Overflow")
        pass

    def dequeue(self):
        # TODO (ý c): nếu rỗng thì raise IndexError("Underflow")
        pass

    def front(self):
        # TODO (ý c): trả về phần tử đầu không xóa (rỗng trả None)
        pass


class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # TODO (ý d & e): cài đặt __str__, __add__, __sub__, __eq__, __abs__
'''

_P6_SOLUTION = '''import math


class MyStack:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity phải > 0.")
        self.__capacity = int(capacity)
        self.__stack = []

    def isEmpty(self) -> bool:
        return len(self.__stack) == 0

    def isFull(self) -> bool:
        return len(self.__stack) == self.__capacity

    def push(self, value):
        if self.isFull():
            raise OverflowError("Overflow")
        self.__stack.append(value)

    def pop(self):
        if self.isEmpty():
            raise IndexError("Underflow")
        return self.__stack.pop()

    def top(self):
        return None if self.isEmpty() else self.__stack[-1]


class MyQueue:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity phải > 0.")
        self.__capacity = int(capacity)
        self.__queue = []

    def isEmpty(self) -> bool:
        return len(self.__queue) == 0

    def isFull(self) -> bool:
        return len(self.__queue) == self.__capacity

    def enqueue(self, value):
        if self.isFull():
            raise OverflowError("Overflow")
        self.__queue.append(value)

    def dequeue(self):
        if self.isEmpty():
            raise IndexError("Underflow")
        return self.__queue.pop(0)

    def front(self):
        return None if self.isEmpty() else self.__queue[0]


class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __eq__(self, other) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)
'''

_P6_TESTS = [
    {
        "id": "a",
        "label": "Ý (a) MyStack: push, pop (LIFO), top, isEmpty, isFull",
        "points": 2.0,
        "code": '''
st = ns["MyStack"](2)
assert st.isEmpty() and not st.isFull()
st.push(10); st.push(20)
assert st.isFull() and st.top() == 20
assert st.pop() == 20 and st.pop() == 10 and st.isEmpty()
''',
    },
    {
        "id": "b",
        "label": "Ý (b) MyStack xử lý ngoại lệ Overflow / Underflow",
        "points": 2.0,
        "code": '''
st = ns["MyStack"](1)
try:
    st.pop()
    raise AssertionError("pop trên stack rỗng phải báo lỗi")
except (IndexError, RuntimeError):
    pass
st.push(1)
try:
    st.push(2)
    raise AssertionError("push trên stack đầy phải báo OverflowError")
except (OverflowError, RuntimeError):
    pass
''',
    },
    {
        "id": "c",
        "label": "Ý (c) MyQueue: enqueue, dequeue (FIFO), front & Overflow/Underflow",
        "points": 2.0,
        "code": '''
q = ns["MyQueue"](2)
assert q.isEmpty()
q.enqueue("A"); q.enqueue("B")
assert q.isFull() and q.front() == "A"
assert q.dequeue() == "A" and q.dequeue() == "B" and q.isEmpty()
try:
    q.dequeue()
    raise AssertionError("dequeue khi rỗng phải báo lỗi")
except (IndexError, RuntimeError):
    pass
''',
    },
    {
        "id": "d",
        "label": "Ý (d) Vector2D: __str__, __add__, __sub__",
        "points": 2.0,
        "code": '''
V = ns["Vector2D"]
v1, v2 = V(3, 4), V(1, 2)
assert str(v1) == "(3, 4)"
s = v1 + v2
d = v1 - v2
assert (s.x, s.y) == (4, 6) and (d.x, d.y) == (2, 2)
''',
    },
    {
        "id": "e",
        "label": "Ý (e) Vector2D: __eq__ và __abs__",
        "points": 2.0,
        "code": '''
V = ns["Vector2D"]
assert V(3, 4) == V(3, 4)
assert not (V(3, 4) == V(1, 2))
assert math.isclose(abs(V(3, 4)), 5.0)
''',
    },
]


OOP_PROBLEMS = [
    {
        "id": "delivery_fleet",
        "code_tag": "OOP01",
        "title": "OOP01. Hệ thống Đội xe Giao hàng (DeliveryFleet)",
        "chapter": "BTOOP2 · Kế thừa, Đa hình & Composition",
        "badge": "10.0 điểm · 6 ý (a–f)",
        "difficulty": "Trung bình - Khó",
        "is_exam_focus": True,
        "summary": (
            "Thiết kế hệ thống OOP quản lý 3 nhóm phương tiện (ElectricBike, CargoVan, RefrigeratedTruck) "
            "kế thừa DeliveryVehicle, lớp quản lý DeliveryFleet chứng minh tính đa hình và ServicePolicy ghép bằng composition."
        ),
        "table_headers": ["Loại đối tượng", "Đặc điểm", "Ràng buộc", "Cách xác định chi phí chuyến đi"],
        "specs_table": [
            ["ElectricBike", "Xe điện giao hàng nhẹ", "distanceKm > 0", "distanceKm × 900"],
            ["CargoVan", "Xe van chở hàng", "distanceKm > 0", "distanceKm × 3.200 + 40.000"],
            ["RefrigeratedTruck", "Xe tải lạnh", "distanceKm > 0", "distanceKm × 5.500 + maxLoadKg × 25 + 120.000"],
        ],
        "requirements": [
            {"part": "(a) 1.0đ", "text": "Thiết kế lớp cơ sở DeliveryVehicle gồm vehicleId, provider, maxLoadKg (> 0), purchasePrice (> 0); cung cấp calculateTripCost(distanceKm) từ chối distanceKm <= 0 và describe()."},
            {"part": "(b) 2.0đ", "text": "Xây dựng ElectricBike, CargoVan, RefrigeratedTruck kế thừa DeliveryVehicle, ghi đè calculateTripCost(distanceKm) và describe()."},
            {"part": "(c) 2.0đ", "text": "Xây dựng DeliveryFleet(name) gồm vehicles và các phương thức: addVehicle(vehicle) (lưu đúng object), printVehicles(), totalTripCost(distanceKm), findLargestCapacityVehicle() (cùng tải trọng chọn xe trước, rỗng trả None)."},
            {"part": "(d) 1.5đ", "text": "Chứng minh đa hình trên 6 phương tiện (2 mỗi loại) trong một vòng lặp duy nhất — không dùng if/elif, type(), isinstance() trong totalTripCost() và printVehicles()."},
            {"part": "(e) 1.5đ", "text": "Cài đặt sortVehiclesByTripCost(D) tăng dần theo chi phí (bằng chi phí ưu tiên maxLoadKg nhỏ hơn, rồi thứ tự ban đầu) và findHighestTripCostVehicle(D)."},
            {"part": "(f) 2.0đ", "text": "Xây dựng ServicePolicy(serviceRate in [0,1], fixedFee >= 0) với calculateServiceFee(purchasePrice), ghép vào DeliveryVehicle bằng composition, hỗ trợ đổi policy lúc chạy và tính monthlyServiceCost()."},
        ],
        "uml_diagram": (
            "  ServicePolicy                                   DeliveryVehicle\n"
            "  ─────────────────────                           ───────────────────────────────────\n"
            "  - __serviceRate: float   <◆────── Composition ─── - __vehicleId: str\n"
            "  - __fixedFee: float                             - __provider: str\n"
            "  + calculateServiceFee(price)                    - __maxLoadKg: float (>0)\n"
            "                                                  - __purchasePrice: float (>0)\n"
            "  DeliveryFleet                                   - __servicePolicy: ServicePolicy\n"
            "  ─────────────────────                           + calculateTripCost(d)\n"
            "  + name: str                                     + calculateServiceFee()\n"
            "  + vehicles: list  ───── Aggregation ◇ ────────► + describe()\n"
            "  + addVehicle(v)                                         ▲ (is-a)\n"
            "  + printVehicles()                        ┌──────────────┼──────────────┐\n"
            "  + totalTripCost(d)                 ElectricBike     CargoVan     RefrigeratedTruck\n"
            "  + monthlyServiceCost()             (0.00, 0)       (0.015, 30k)   (0.025, 80k)"
        ),
        "hints": [
            {"title": "Gợi ý (a) & (f): Bảo vệ dữ liệu bằng @property", "body": "Dùng setter cho maxLoadKg, purchasePrice, serviceRate, fixedFee. Trong setter của servicePolicy, tạo bản sao ServicePolicy(policy.serviceRate, policy.fixedFee) để đảm bảo đúng tính chất Composition."},
            {"title": "Gợi ý (d): Đa hình sạch", "body": "Trong DeliveryFleet.totalTripCost(D), chỉ viết: sum(v.calculateTripCost(D) for v in self.vehicles). Tuyệt đối không kiểm tra isinstance(v, ElectricBike)..."},
            {"title": "Gợi ý (e): Sắp xếp đa tiêu chí giữ thứ tự ổn định", "body": "sorted(self.vehicles, key=lambda v: (v.calculateTripCost(D), v.maxLoadKg)) tận dụng Timsort ổn định của Python: cùng (cost, maxLoadKg) tự động giữ thứ tự xuất hiện ban đầu."},
        ],
        "sample_usage": (
            'fleet = DeliveryFleet("Test Nhanh")\n'
            'fleet.addVehicle(ElectricBike("EB01", "VinFast", 80, 22_000_000))\n'
            'fleet.addVehicle(CargoVan("CV01", "Suzuki", 800, 350_000_000))\n'
            'fleet.addVehicle(RefrigeratedTruck("RT01", "Hino", 3500, 1_200_000_000))\n'
            'fleet.printVehicles()\n'
            'print("Tổng chi phí 20km:", fleet.totalTripCost(20))\n'
            'print("Phí dịch vụ tháng:", fleet.monthlyServiceCost())'
        ),
        "starter_code": _P1_STARTER,
        "reference_solution": _P1_SOLUTION,
        "test_cases": _P1_TESTS,
    },
    {
        "id": "real_estate",
        "code_tag": "OOP02",
        "title": "OOP02. Quản lý Bất Động Sản & Phí Kinh Doanh",
        "chapter": "BAITAPHDT Câu 3 · Abstract Class & Interface",
        "badge": "10.0 điểm · 5 ý (a–e)",
        "difficulty": "Cơ bản - Trung bình",
        "is_exam_focus": True,
        "summary": "Thiết kế lớp trừu tượng BatDongSan(ABC), giao diện PhiKinhDoanh(ABC) và 4 lớp con DatTrong, NhaO, KhachSan, BietThu; sau đó quản lý trong lớp CongTyBDS.",
        "table_headers": ["Loại BĐS", "Thuộc tính riêng", "Giá trị bất động sản", "Phí kinh doanh"],
        "specs_table": [
            ["DatTrong", "Không có", "diện tích × 30.000.000", "Không đóng"],
            ["NhaO", "so_lau", "diện tích × 60.000.000 + so_lau × 100.000.000", "Không đóng"],
            ["KhachSan", "so_sao", "diện tích × 70.000.000 + so_sao × 50.000.000", "chieu_rong × 10.000"],
            ["BietThu", "Không có", "diện tích × 100.000.000", "chieu_rong × 5.000"],
        ],
        "requirements": [
            {"part": "(a) 2.5đ", "text": "Thiết kế BatDongSan(ABC) gồm ma_so, chieu_dai, chieu_rong, tinh_dien_tich(), @abstractmethod tinh_gia_tri() và 4 lớp con."},
            {"part": "(b) 2.0đ", "text": "Thiết kế giao diện PhiKinhDoanh(ABC) có @abstractmethod tinh_phi_kinh_doanh(). Chỉ KhachSan và BietThu kế thừa PhiKinhDoanh."},
            {"part": "(c) 1.5đ", "text": "Xây dựng CongTyBDS với them_bds(bds) kiểm tra kiểu BatDongSan trước khi thêm vào ds_bds."},
            {"part": "(d) 2.0đ", "text": "Cài đặt dem_theo_loai() trả về dict {'DatTrong', 'NhaO', 'KhachSan', 'BietThu'} và loc_dien_tich_lon_hon(nguong=1000)."},
            {"part": "(e) 2.0đ", "text": "Cài đặt tong_phi_kinh_doanh() bằng isinstance(bds, PhiKinhDoanh)."},
        ],
        "uml_diagram": (
            "      <<abstract>> BatDongSan                  <<interface>> PhiKinhDoanh\n"
            "      ───────────────────────────                  ──────────────────────────\n"
            "      + ma_so, chieu_dai, chieu_rong               + tinh_phi_kinh_doanh()\n"
            "      + tinh_dien_tich()\n"
            "      + {abstract} tinh_gia_tri()\n"
            "             ▲                                                ▲\n"
            "    ┌────────┼────────┬───────────────┐                       │\n"
            " DatTrong   NhaO   KhachSan ──────(implements)────────────────┤\n"
            "                    BietThu ──────(implements)────────────────┘"
        ),
        "hints": [
            {"title": "Gợi ý đa kế thừa", "body": "KhachSan và BietThu kế thừa đồng thời (BatDongSan, PhiKinhDoanh) và bắt buộc cài đặt cả tinh_gia_tri(), mo_ta(), tinh_phi_kinh_doanh()."},
            {"title": "Gợi ý tính tổng phí", "body": "Dùng sum(b.tinh_phi_kinh_doanh() for b in self.ds_bds if isinstance(b, PhiKinhDoanh)) thay vì kiểm tra từng tên lớp con."},
        ],
        "sample_usage": (
            'ct = CongTyBDS("ABC")\n'
            'ct.them_bds(DatTrong("DT01", 50, 30))\n'
            'ct.them_bds(NhaO("NO01", 10, 20, 3))\n'
            'ct.them_bds(KhachSan("KS01", 40, 30, 5))\n'
            'ct.them_bds(BietThu("BT01", 20, 25))\n'
            'print("Thống kê:", ct.dem_theo_loai())\n'
            'print("Tổng phí KD:", ct.tong_phi_kinh_doanh())'
        ),
        "starter_code": _P2_STARTER,
        "reference_solution": _P2_SOLUTION,
        "test_cases": _P2_TESTS,
    },
    {
        "id": "ward_management",
        "code_tag": "OOP03",
        "title": "OOP03. Quản lý Nhân khẩu trong Phường (Ward)",
        "chapter": "BAITAPHDT Câu 1 · Aggregation & Polymorphism",
        "badge": "10.0 điểm · 5 ý (a–e)",
        "difficulty": "Cơ bản",
        "is_exam_focus": False,
        "summary": "Xây dựng hệ thống quản lý cư dân trong một Phường (Ward) gồm Student, Teacher, Doctor kế thừa từ Person(ABC).",
        "table_headers": ["Lớp", "Thuộc tính", "Phương thức chính", "Ghi chú"],
        "specs_table": [
            ["Person (ABC)", "_name, _yob", "get_yob(), abstract describe()", "Lớp cha trừu tượng"],
            ["Student", "+ __grade", "describe()", "Kế thừa Person"],
            ["Teacher", "+ __subject", "describe()", "Kế thừa Person"],
            ["Doctor", "+ __specialist", "describe()", "Kế thừa Person"],
            ["Ward", "__name, __listPeople", "addPerson, describe, countDoctor, sortAge, aveTeacherYearOfBirth", "Aggregation ◇ Person"],
        ],
        "requirements": [
            {"part": "(a) 2.0đ", "text": "Cài đặt Person(ABC), Student, Teacher, Doctor với phương thức describe() in thông tin đối tượng."},
            {"part": "(b) 2.0đ", "text": "Cài đặt Ward.addPerson(person) và Ward.describe() in tên Ward cùng toàn bộ thành viên."},
            {"part": "(c) 2.0đ", "text": "Cài đặt countDoctor() đếm số lượng Doctor trong Ward."},
            {"part": "(d) 2.0đ", "text": "Cài đặt sortAge() sắp xếp mọi người theo tuổi tăng dần (tức năm sinh yob giảm dần)."},
            {"part": "(e) 2.0đ", "text": "Cài đặt aveTeacherYearOfBirth() tính trung bình năm sinh của các Teacher."},
        ],
        "uml_diagram": (
            "  Ward                               Person (ABC)\n"
            "  ──────────────────────             ─────────────────────\n"
            "  - __name: str                      # _name: str\n"
            "  - __listPeople: list  ──── ◇ ────► # _yob: int\n"
            "  + addPerson(p)                     + get_yob(): int\n"
            "  + countDoctor(): int               + {abstract} describe()\n"
            "  + sortAge()                              ▲\n"
            "  + aveTeacherYearOfBirth()       ┌────────┼────────┐\n"
            "                              Student   Teacher   Doctor"
        ),
        "hints": [
            {"title": "Gợi ý sortAge()", "body": "Tuổi tăng dần nghĩa là người trẻ (năm sinh lớn) đứng trước, người lớn tuổi (năm sinh nhỏ) đứng sau -> sort(key=lambda p: p.get_yob(), reverse=True)."},
        ],
        "sample_usage": (
            'w = Ward("Ward1")\n'
            'w.addPerson(Student("An", 2010, "7"))\n'
            'w.addPerson(Teacher("Binh", 1980, "Math"))\n'
            'w.addPerson(Doctor("Chi", 1975, "Cardio"))\n'
            'w.sortAge()\n'
            'w.describe()\n'
            'print("Doctors:", w.countDoctor(), "| Avg Teacher YoB:", w.aveTeacherYearOfBirth())'
        ),
        "starter_code": _P3_STARTER,
        "reference_solution": _P3_SOLUTION,
        "test_cases": _P3_TESTS,
    },
    {
        "id": "employee_payroll",
        "code_tag": "OOP04",
        "title": "OOP04. Quản lý Nhân viên & Tính lương (CongTy)",
        "chapter": "BAITAPHDT Câu 2 · Has-a Địa chỉ & Is-a Nhân viên",
        "badge": "10.0 điểm · 5 ý (a–e)",
        "difficulty": "Cơ bản",
        "is_exam_focus": False,
        "summary": "Quản lý nhân viên văn phòng và nhân viên sản xuất kết hợp đối tượng DiaChi (quan hệ Has-a) và tính lương đa hình.",
        "table_headers": ["Lớp", "Thuộc tính", "Công thức tính lương", "Quan hệ"],
        "specs_table": [
            ["DiaChi", "soNha, tenDuong, tenQuan, city", "—", "Thành phần của NhanVien"],
            ["NhanVienSanXuat", "+ luongCB, soSP", "luongCB + soSP × 5.000", "Kế thừa NhanVien"],
            ["NhanVienVanPhong", "+ soNgayLamViec", "soNgayLamViec × 100.000", "Kế thừa NhanVien"],
        ],
        "requirements": [
            {"part": "(a) 2.0đ", "text": "Tạo lớp DiaChi và lớp trừu tượng NhanVien(ABC) chứa hoTen, ngaySinh, diaChi và @abstractmethod tinhLuong()."},
            {"part": "(b) 2.0đ", "text": "Tạo NhanVienSanXuat cài đặt tinhLuong() = luongCB + soSP * 5000."},
            {"part": "(c) 2.0đ", "text": "Tạo NhanVienVanPhong cài đặt tinhLuong() = soNgayLamViec * 100000."},
            {"part": "(d) 2.0đ", "text": "Cài đặt inThongTin() in đầy đủ thông tin và lương nhân viên."},
            {"part": "(e) 2.0đ", "text": "Xây dựng CongTy lưu ds_sx, ds_vp cùng tong_luong_toan_cong_ty() và tim_luong_cao_nhat()."},
        ],
        "uml_diagram": (
            "  NhanVien (ABC) ────── Has-a ─────► DiaChi\n"
            "  - hoTen, ngaySinh, diaChi          - soNha, tenDuong, tenQuan, city\n"
            "  + {abstract} tinhLuong()\n"
            "         ▲\n"
            "    ┌────┴────────────────┐\n"
            "  NhanVienSanXuat     NhanVienVanPhong"
        ),
        "hints": [
            {"title": "Gợi ý định dạng ngày sinh", "body": "Dùng import datetime as dt và ngaySinh.strftime('%d/%m/%Y') nếu truyền đối tượng dt.date."},
        ],
        "sample_usage": (
            'import datetime as dt\n'
            'ct = CongTy()\n'
            'dc = DiaChi("17A", "Trần Phú", "Quận 9", "TP.HCM")\n'
            'ct.them_san_xuat(NhanVienSanXuat("An", dt.date(2002, 5, 1), dc, 6_000_000, 100))\n'
            'ct.them_van_phong(NhanVienVanPhong("Bình", dt.date(2001, 3, 8), dc, 25))\n'
            'print("Tổng lương:", ct.tong_luong_toan_cong_ty())'
        ),
        "starter_code": _P4_STARTER,
        "reference_solution": _P4_SOLUTION,
        "test_cases": _P4_TESTS,
    },
    {
        "id": "transaction_system",
        "code_tag": "OOP05",
        "title": "OOP05. Quản lý Giao dịch Vàng & Tiền tệ",
        "chapter": "w08-w09 Câu 7 · Kế thừa & Thống kê",
        "badge": "10.0 điểm · 5 ý (a–e)",
        "difficulty": "Trung bình",
        "is_exam_focus": False,
        "summary": "Quản lý danh sách giao dịch vàng và giao dịch tiền tệ kế thừa từ GiaoDich, tính tổng số lượng, tổng thành tiền từng loại và lợi nhuận theo ngày.",
        "table_headers": ["Loại giao dịch", "Thuộc tính", "Công thức thành tiền", "Lợi nhuận"],
        "specs_table": [
            ["GiaoDich (Vàng)", "ma_gd, ngay_gd, don_gia, so_luong, loai", "so_luong × don_gia", "0"],
            ["GiaoDichTienTe (mua)", "+ ty_gia, loai_tien, loai_gd='mua'", "so_luong × ty_gia", "0"],
            ["GiaoDichTienTe (bán)", "+ ty_gia, loai_tien, loai_gd='bán'", "(so_luong × ty_gia) × 1.05", "5% tiền gốc"],
        ],
        "requirements": [
            {"part": "(a) 2.0đ", "text": "Tạo lớp GiaoDich với thuộc tính chung và tinh_thanh_tien()."},
            {"part": "(b) 2.5đ", "text": "Tạo lớp GiaoDichTienTe kế thừa GiaoDich, ghi đè tinh_thanh_tien() theo loại giao dịch mua/bán."},
            {"part": "(c) 1.5đ", "text": "Cài đặt QuanLyGiaoDich.tong_so_luong_tung_loai() trả về {'vang': ..., 'tien_te': ...}."},
            {"part": "(d) 2.0đ", "text": "Cài đặt QuanLyGiaoDich.tong_thanh_tien_tung_loai() trả về {'vang': ..., 'tien_te': ...}."},
            {"part": "(e) 2.0đ", "text": "Cài đặt loi_nhuan_theo_ngay() gom tổng lợi nhuận theo từng ngay_gd."},
        ],
        "uml_diagram": (
            "  GiaoDich (Vàng)                     QuanLyGiaoDich\n"
            "  ──────────────────────              ─────────────────────────────\n"
            "  + ma_gd, ngay_gd, don_gia           + ds_gd: list[GiaoDich]\n"
            "  + so_luong, loai                    + them_giao_dich(gd)\n"
            "  + tinh_thanh_tien()                 + tong_so_luong_tung_loai()\n"
            "         ▲                            + tong_thanh_tien_tung_loai()\n"
            "  GiaoDichTienTe (+ loai_gd)          + loi_nhuan_theo_ngay()"
        ),
        "hints": [
            {"title": "Cạm bẫy isinstance với lớp con", "body": "Vì GiaoDichTienTe kế thừa GiaoDich nên isinstance(gd, GiaoDich) luôn True! Khi thống kê phải kiểm tra isinstance(gd, GiaoDichTienTe) trước."},
        ],
        "sample_usage": (
            'ql = QuanLyGiaoDich()\n'
            'ql.them_giao_dich(GiaoDich("G1", "18/12", 8_000_000, 2, "9999"))\n'
            'ql.them_giao_dich(GiaoDichTienTe("T1", "18/12", 25_000, 100, "USD", "bán"))\n'
            'print("Số lượng:", ql.tong_so_luong_tung_loai())\n'
            'print("Thành tiền:", ql.tong_thanh_tien_tung_loai())\n'
            'print("Lợi nhuận:", ql.loi_nhuan_theo_ngay())'
        ),
        "starter_code": _P5_STARTER,
        "reference_solution": _P5_SOLUTION,
        "test_cases": _P5_TESTS,
    },
    {
        "id": "stack_queue_oop",
        "code_tag": "OOP06",
        "title": "OOP06. Cấu trúc Dữ liệu Stack, Queue & Vector Magic Methods",
        "chapter": "Python_OOP · LIFO, FIFO & Nạp chồng Toán tử",
        "badge": "10.0 điểm · 5 ý (a–e)",
        "difficulty": "Cơ bản - Trung bình",
        "is_exam_focus": False,
        "summary": "Xây dựng các lớp cấu trúc dữ liệu Stack (LIFO), Queue (FIFO) có kiểm soát dung lượng capacity và lớp Vector2D nạp chồng toán tử Python.",
        "table_headers": ["Lớp", "Nguyên lý / Chức năng", "Ngoại lệ / Toán tử", "Chi tiết"],
        "specs_table": [
            ["MyStack", "LIFO (đỉnh ở cuối list)", "OverflowError / IndexError", "push, pop, top, isEmpty, isFull"],
            ["MyQueue", "FIFO (thêm cuối, lấy đầu)", "OverflowError / IndexError", "enqueue, dequeue, front, isEmpty, isFull"],
            ["Vector2D", "Vector hai chiều (x, y)", "__str__, +, -, ==, abs()", "__add__, __sub__, __eq__, __abs__"],
        ],
        "requirements": [
            {"part": "(a) 2.0đ", "text": "Cài đặt MyStack(capacity) với isEmpty, isFull, push, pop, top hoạt động theo LIFO."},
            {"part": "(b) 2.0đ", "text": "Xử lý ngoại lệ OverflowError khi push vào Stack đầy và IndexError khi pop Stack rỗng."},
            {"part": "(c) 2.0đ", "text": "Cài đặt MyQueue(capacity) với isEmpty, isFull, enqueue, dequeue (FIFO), front."},
            {"part": "(d) 2.0đ", "text": "Cài đặt Vector2D(x, y) với __str__ ('(x, y)'), __add__ (+) và __sub__ (-)."},
            {"part": "(e) 2.0đ", "text": "Cài đặt __eq__ (==) và __abs__ (độ dài Euclid sqrt(x^2 + y^2)) cho Vector2D."},
        ],
        "uml_diagram": (
            "  MyStack                   MyQueue                   Vector2D\n"
            "  ───────────────────       ───────────────────       ──────────────────\n"
            "  - __capacity: int         - __capacity: int         + x, y: float\n"
            "  - __stack: list           - __queue: list           + __str__(), __eq__()\n"
            "  + push(), pop(), top()    + enqueue(), dequeue()    + __add__(), __sub__()\n"
            "  + isEmpty(), isFull()     + front(), isEmpty()      + __abs__()"
        ),
        "hints": [
            {"title": "Gợi ý Queue & Vector", "body": "Trong MyQueue.dequeue(), dùng self.__queue.pop(0). Trong Vector2D.__abs__(), dùng math.hypot(self.x, self.y)."},
        ],
        "sample_usage": (
            'st = MyStack(3)\n'
            'st.push(10); st.push(20)\n'
            'print("Stack pop:", st.pop())\n'
            'v1, v2 = Vector2D(3, 4), Vector2D(1, 2)\n'
            'print("v1 + v2 =", v1 + v2, "| |v1| =", abs(v1))'
        ),
        "starter_code": _P6_STARTER,
        "reference_solution": _P6_SOLUTION,
        "test_cases": _P6_TESTS,
    },
]
