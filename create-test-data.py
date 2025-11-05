import json 

SUBS = {
    'CA.SIG.IN.HOME' : 'CA_SIG_IN_HOME',
    'CA.FATHER.IN.HOME': 'CA_FATHER_IN_HOME',
    'CA.MOTHER.IN.HOME': 'CA_MOTHER_IN_HOME',
    'CA.FATHER.OUT.HOME': 'CA_FATHER_OUT_HOME',
    'CA.MOTHER.OUT.HOME': 'CA_MOTHER_OUT_HOME',
    'DATE.TIME' : 'DATE_TIME',
    'ST.CENT': 'ST_CENT',
    'ED.CENT': 'ED_CENT',
    'IN.HOME.SIBLINGS': 'IN_HOME_SIBLINGS',
    'HIST.FIRES': 'HIST_FIRES',
    'SPC.NEEDS.PREP.ADULT': 'SPC_NEEDS_PREP_ADULT',
    'OR.HEAR.OFFENSE': 'OR_HEAR_OFFENSE',
    'PAROLE.STATUS': 'PAROLE_STATUS',
    'IC.POINTER': 'IC_POINTER',
    'MF.POINTER': 'MF_POINTER',
    '045.POINTER': '045_POINTER',
    'SS.POINTER': 'SS_POINTER',
    'RT.POINTER': 'RT_POINTER',
    'PROGRAM.LOC.TYPE': 'PROGRAM_LOC_TYPE',
    'PROGRAM.LOC': 'PROGRAM_LOC',
    'TYPE.STAY': 'TYPE_STAY',
    'OUT.HOME.DSCH.REASON': 'OUT_HOME_DSCH_REASON',
    'CUR.OFF':'CUR_OFF',
    'SUB.ABUSE': 'SUB_ABUSE',
    'CRIMINAL.CHILD': 'CRIMINAL_CHILD',
    'MENTAL.RETARDATION': 'MENTAL_RETARDATION',
    'MENTAL.ILL': 'MENTAL_ILL',
    'PHYSICAL.ILL': 'PHYSICAL_ILL',
    'RETRIEVE.NBR': 'RETRIEVE_NBR',
    'LACK.DISP': 'LACK_DISP',
    'DEV.HISTORY': 'DEV_HISTORY',
    'PHYSICAL.HEALTH': 'PHYSICAL_HELATH',
    'MENTAL.HEALTH': 'MENTAL_HELATH',
    'ASSAULT.BEHAV': 'ASSAULT_BEHAV',
    'CHILDS.RELATIONSHIPS': 'CHILDS_RELATIONSHIPS',
    'OVERALL.FAMILY': 'OVERALL_FAMILY',
    'EDU.PROBLEMS': 'EDU_PROBLEMS',
    'LICENSE.TYPE': 'LICENSE_TYPE',
    'CONTACT.PERSON': 'CONTACT_PERSON',
    'REC.TYPE': 'REC_TYPE',
    'END.DATE': 'END_DATE',
    'BEG.MON.AGE':'BEG_MON_AGE',
    'IN.PROGRESS': 'IN_PROGRESS',
    'CLASSIFYING.OFFENSE': 'CLASSIFYING_OFFENSE',
    'DHR.NBR': 'DHR_NBR',
    'EYE.COLOR': 'EYE_COLOR',
    'HAIR.COLOR': 'HAIR_COLOR',
    'ERD.DATE': 'ERD_DATE',
    'OPEN.DIRECTIVE': 'OPEN_DIRECTIVE',
    'SID.NBR': 'SID_NBR',
    'SS.COUNTER': 'SS_COUNTER',
    'DOB.VERIFIED': 'DOB_VERIFIED',
    'MR.FLAG': 'MR_FLAG',
    'HAB.FEL': 'HAB_FEL',
    'COURT.ORD.TRTMNT': 'COURT_ORD_TRTMNT',
    'COURT.RVW.FLAG': 'COURT_RVW_FLAG',
    'MIN.LOSS.REC': 'MIN_LOSS_REC',
    'SEV.LVL': 'SEV_LVL',
    'RLGN.PREF': 'RLGN_PREF',
    'TEST.DATE': 'TEST_DATE',
    'FULL.SCALE': 'FULL_SCALE',
    'TEST.NAME': 'TEST_NAME',
    'PRIMARY.LANGUAGE': 'PRIMARY_LANGUAGE',
    'SUPV.PO': 'SPV_PO',
    'CC.LOC.AREA': 'CC_LOC_AREA',
    'IL.STATUS': 'IL_STATUS',
    'GED.PASSED': 'GED_PASSED',
    'HS.DIPLOMA': 'HS_DIPLOMA',
    'MEDICAID.ELIG': 'MEDICAID_ELIG',
    'RECEIVE.MEDICAID': 'RECEIVE_MEDICAID',
    'HISTORY.ABUSE': 'HISTORY_ABUSE',
    'AWAY.HOME': 'AWAY_HOME',
    'NBR.OUT.HOME': 'NBR_OUT_HOME',
    'NBR.FAILED.ADOPT': 'NBR_FAILED_ADOPT',
    'OUT.HOME.DSCH.DATE': 'OUT_HOME_DSCH_DATE',
    'MNG.CONSERVATOR': 'MNG_CONSERVATOR',
    'FAM.PARTICIPATE': 'FAM_PARTICIPATE',
    'DAD.RTS.TRMNATED': 'DAD_RTS_TRMNATED',
    'MOM.RTS.TRMNATED': 'MOM_RTS_TRMNATED',
    'CAUSE.NBR': 'CAUSE_NBR',
    'FAMILY.CODE': 'FAMILY_CODE',
    'FELINY.CAT': 'FELINY_CAT',
    'CL.FELINY.CAT': 'CL_FELINY_CAT',
    'JUDGES.NAME': 'JUDGES_NAME',
    'OH.NBR': 'OH_NBR',
    'PARENTS.MARITAL.STATUS': 'PARENTS_MARITAL_STATUS',
    'PL.NBR': 'PL_NBR',
    'ID.NBR': 'ID_NBR',
    'ALCOHOL.LVL': 'ALCOHOL_LVL',
    'INHALANT.LVL': 'INHALANT_LVL',
    'PROB.FAIL.OFFENSE.CODE': 'PROB_FAIL_OFFENSE_CODE',
    'SCHOOL.DISTRICT': 'SCHOOL_DISTRICT',
    'CLASS.TYPE': 'CLASS_TYPE',
    'REASON.CLAUSE': 'REASON_CLAUSE',
    'GANG.RELATED': 'GANG_RELATED',
    'COCAINE.LVL': 'COCAINE_LVL',
    'MARIJUANA.LVL': 'MARIJUANA_LVL',
    'EDU.NEEDS': 'EDU_NEEDS',
    'ADJ.DISP.DATE': 'ADJ_DISP_DATE',
    'SUBSTANCE.ABUSE.PLACE.REQ': 'SUBSTANCE_ABUSE_PLACE_REQ',
    'MF.REC': 'MF_REC',
    'PAROLE.STAT.FLAG': 'PAROLE_STAT_FLAG',
    'RECEP.TYPE.ADM': 'RECEP_TYPE_ADM',
    'TEMP.ADM.FLAG': 'TEMP_ADM_FLAG',
    'IN.NON.TYC.DET': 'IN_NON_TYC_DET',
    'ON.ESC': 'ON_ESC',
    'ON.FRLO': 'ON_FRLO',
    'TYPE.SERV': 'TYPE_SERV',
    'PYMNT.PERIOD': 'PYMNT_PERIOD',
    'SERV.DAYS': 'SERV_DAYS',
    'RATE.CODE': 'RATE_CODE',
    'REASON.CODE': 'REASON_CODE',
    'LUMP.POINTER': 'LUMP_POINTER',
    'IL.FLAG': 'IL_FLAG',
    'PREV.NONTMP.LOC.TYPE': 'PREV_NONTMP_LOC_TYPE',
    'PREV.NONTMP.LOC': 'PREV_NONTMP_LOC',
    'LOC.TYPE': 'LOC_TYPE',
    'AS.POINTER.NBR': 'AS_POINTER_NBR',
    'AS.POINTER': 'AS_POINTER',
    'RT.LEVEL.OF.CARE': 'RT_LEVEL_OF_CARE',
    'TYPE.FRLO': 'ST_TYPE_FRLO',
    'DAYS.PAID': 'ST_DAYS_PAID'
}

def sub_key(dotted_key):
    new_text = dotted_key
    for sub in SUBS:
        if sub in dotted_key:
            new_text = dotted_key.replace(sub, SUBS.get(sub))
            break

    return new_text

def read_file_into_dict(filepath):
    data = []
    try:
        with open(filepath, 'r') as file:
            rcd = {}
            for line in file:
                parts = line.split('=', 1)
                dotted_key = parts[0].strip()
                if dotted_key.startswith("*ENDREC:"):
                    continue
                if dotted_key.startswith("*FILE:"):
                    if rcd:
                        data.append(rcd)
                    rcd = {}
                    continue
                value = parts[1]
                dotted_key = sub_key(dotted_key)
                parts = dotted_key.split('.')
                current_dict = rcd
                for i, part in enumerate(parts):
                    if part == 'CCS':
                        continue
                    part = part.lower()
                    if i == len(parts) - 1:  # Last part is the actual key for the value
                        current_dict[part] = value
                    else:
                        if part not in current_dict or not isinstance(current_dict[part], dict):
                            current_dict[part] = {}   
                        current_dict = current_dict[part]


    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return data

# Example usage:
if __name__ == "__main__":
    file_name = "./test-data/data-model.txt"
    data = read_file_into_dict(file_name)
    
    with open("./test-data/test-data.json", "w") as f:
        json.dump(data, f, indent=4)