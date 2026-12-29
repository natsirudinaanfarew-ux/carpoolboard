# === Stage 24: Делёж расходов ===
# Project: CarpoolBoard
def split_fuel_costs(trip):
    """Разделить расходы на топливо между участниками поездки поровну."""
    fuel_cost = trip.get('fuel_cost', 0)
    passengers = trip.get('passengers', [])
    if not passengers:
        return []
    share = fuel_cost / len(passengers)
    return {name: share for name in passengers}


def calculate_fuel_cost(distance, consumption, fuel_price):
    """Рассчитать стоимость топлива по дистанции, расходу и цене за литр."""
    liters = distance / consumption
    return liters * fuel_price


def calculate_fuel_cost_by_distance(distance, total_distance, fuel_price):
    """Разделить стоимость топлива пропорционально пройденному расстоянию."""
    fuel_cost = calculate_fuel_cost(distance, 10, fuel_price)
    share = fuel_cost * (distance / total_distance)
    return share


def split_fuel_costs_by_distance(trip):
    """Разделить расходы на топливо по фактически пройденному расстоянию."""
    total_distance = trip.get('total_distance', 0)
    fuel_price = trip.get('fuel_price', 0)
    passengers = trip.get('passengers', [])
    if not passengers or total_distance == 0:
        return {name: 0 for name in passengers}
    shares = {
        name: calculate_fuel_cost_by_distance(distance, total_distance, fuel_price)
        for name, distance in passengers.items()
    }
    return shares


def split_fuel_costs_by_payment(trip):
    """Разделить расходы на топливо пропорционально внесённым взносам пассажиров."""
    fuel_cost = trip.get('fuel_cost', 0)
    payments = trip.get('payments', {})
    total_payment = sum(payments.values())
    if total_payment == 0:
        return {name: 0 for name in payments}
    shares = {
        name: fuel_cost * (payment / total_payment)
        for name, payment in payments.items()
    }
    return shares
