import sys
import os
from pathlib import Path

# Helpers for grabbing variable values from CMakeCache.txt 

def stringquote(s):
    return '\"%s\"' % s

def parseVarLine(line):
	firstSplit = line.split(':',1)
	varName = firstSplit[0]
	typeAndVal = firstSplit[1].split('=',1)
	varType = typeAndVal[0]
	varVal = typeAndVal[1]

	return (varName, varType, varVal)

def stealOptions(fn, varsToSteal):

	opts = {}

	with open(fn, 'r') as f:
		line = f.readline()
		while line:
			str = line.strip()
			line = f.readline()
			if len(str)==0:
				continue
			elif str[0]=='#' or str[0]=='/':
				continue
			else:
				varName, varType, varVal = parseVarLine(str)
				if varType=='STRING':
					varVal = stringquote(varVal)
				if varName in varsToSteal:
					opts[varName] = (varType, varVal)

	return opts
