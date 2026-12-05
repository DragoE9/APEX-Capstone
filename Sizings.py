import math

def two_ph(Vflow,Vdens,Lflow,holdt):
	"""
	Size a 2ph sep. Flows in m^3/h
	holdt in mins
	"""
	vmax = 0.61/(Vdens**0.5)
	min_area = (Vflow/3600)/vmax
	min_D = (4*min_area/math.pi) ** 0.5
	req_V = Lflow * holdt / 60
	req_D = (2*req_V/math.pi) ** 1/3
	if req_D > min_D:
		return (req_D, req_V)
	else:
		return (min_D, math.pi*min_D**3/2)

def surge_volume(flow,holdt,fill):
	"""
	Size a surge volume
	Flow in m^3/h
	holdt in mins
	fill in fraction of total volume
	"""
	V = flow * holdt / 60 * 1/fill
	return ((2*V/math.pi) ** 1/3, V)

if __name__ == "__main__":
	print(two_ph(6164.34872035321,42.2451,70.242658520246,5))