# Review: human-friendly titles for the vocabulary IG

Generated 2026-12-02 for the project lead's review. Write decisions in the **Decision** columns (or anywhere, free-form, as with the deprecation review). Nothing here has been applied yet except the six tentative retitlings already in `RULED_RESOURCE_TITLES`.

## 1. Rules applied to every title (approve or amend)

1. **Titles only.** `CodeSystem.name` and `ValueSet.name` stay exactly as they are (duplicate names are Jira ticket J26).
2. **The `hl7VS-` prefix is dropped** from value set titles. A code system and value set may share a title; only same-type collisions are treated as problems.
3. **Wording:** where Chapter 2C's table name and the symbolic name say the same thing (748 of 820), the table name's wording is used, because it carries the punctuation the symbolic name lost: *Yes/No Indicator*, *Patient's Relationship to Insured*, *Re-Admission Indicator*. Where they disagree (74), I chose; see section 3.
4. **Capitalization:** Title Case; *of, to, and, or, for, in, on, at, by, the, a, an, with, per, from, as* lowercase except as the first word; acronyms upper case (*DRG, ID, MFN, OBR, CP, CWE, BP, TQ, CCL, PCA, UOM, POA, MIME*...).
5. **Code / Codes endings are kept as they are now** until you decide section 4.
6. **Every changed title is a version change.** Almost every one of the 820 resources changes title (at least the `hl7VS-` prefix or the casing), so almost every one gets a new version.

## 2. Same-type collisions with the proposed titles

Compared ignoring case, spaces and punctuation, against all CodeSystems and ValueSets in THO 7.3.0 merged with this IG. 37 groups: 34 are v2 against v3 (or other non-v2) resources, where I propose your suffix **"(v2)"** on the v2 title; one is inside this IG; two are v2 against v2 in THO, which a suffix cannot separate.

| # | Type | This IG | Collides with | Proposed fix | Decision |
|---|---|---|---|---|---|
| 1 | CodeSystem | 0906 *Act Priority* | THO `v3-ActPriority` *ActPriority* | *Act Priority (v2)* | |
| 2 | CodeSystem | 0907 *Confidentiality* | THO `v3-Confidentiality` *Confidentiality* | *Confidentiality (v2)* | |
| 3 | CodeSystem | 0220 *Living Arrangement* | THO `v3-LivingArrangement` *LivingArrangement* | *Living Arrangement (v2)* | |
| 4 | CodeSystem | 0366 *Local/Remote Control State* | THO `v3-LocalRemoteControlState` *LocalRemoteControlState* | *Local/Remote Control State (v2)* | |
| 5 | CodeSystem | 0002 *Marital Status* | THO `v3-MaritalStatus` *MaritalStatus* | *Marital Status (v2)* | |
| 6 | CodeSystem | 0520 *Message Waiting Priority* | THO `v3-MessageWaitingPriority` *MessageWaitingPriority* | *Message Waiting Priority (v2)* | |
| 7 | CodeSystem | 0395 *Modify Indicator* | THO `v3-ModifyIndicator` *ModifyIndicator* | *Modify Indicator (v2)* | |
| 8 | CodeSystem | 0465 *Name/Address Representation* | THO `v2-4000` *name-addressRepresentation* | **No proposal.** THO publishes the same v2 concept under two table numbers; "(v2)" cannot separate them. Leave as is and note in a Jira ticket? | |
| 9 | CodeSystem | 0103 *Processing ID* | THO `v3-ProcessingID` *ProcessingID* | *Processing ID (v2)* | |
| 10 | CodeSystem | 0207 *Processing Mode* | THO `v3-ProcessingMode` *ProcessingMode* | *Processing Mode (v2)* | |
| 11 | CodeSystem | 0091 *Query Priority* | THO `v3-QueryPriority` *QueryPriority* | *Query Priority (v2)* | |
| 12 | CodeSystem | 0209 *Relational Operator* | THO `v3-RelationalOperator` *RelationalOperator* | *Relational Operator (v2)* | |
| 13 | CodeSystem | 0179 *Response Level* | THO `v3-ResponseLevel` *ResponseLevel* | *Response Level (v2)* | |
| 14 | CodeSystem | 0394 *Response Modality* | THO `v3-ResponseModality` *ResponseModality* | *Response Modality (v2)* | |
| 15 | CodeSystem | 0162 *Route of Administration* | THO `v3-RouteOfAdministration` *RouteOfAdministration* | *Route of Administration (v2)* | |
| 16 | CodeSystem | 0504 *Sequence Condition* | THO `v2-0524` *sequenceCondition* | **No proposal.** THO publishes the same v2 concept under two table numbers; "(v2)" cannot separate them. Leave as is and note in a Jira ticket? | |
| 17 | CodeSystem | 0397 *Sequencing* | THO `v3-Sequencing` *Sequencing* | *Sequencing (v2)* | |
| 18 | CodeSystem | 0487 *Specimen Type* | THO `v3-SpecimenType` *SpecimenType* | *Specimen Type (v2)* | |
| 19 | ValueSet | 0906 *Act Priority* | THO `v3-ActPriority` *ActPriority* | *Act Priority (v2)* | |
| 20 | ValueSet | 0907 *Confidentiality* | THO `v3-Confidentiality` *Confidentiality* | *Confidentiality (v2)* | |
| 21 | ValueSet | 0961 *Device Type*; 0657 *Device Type* | &mdash; | 0961 &rarr; *Device Type (SNOMED CT)*: 0961 is SNOMED CT devices, 0657 is v2's manufacturer-defined device kinds. (Medium confidence.) | |
| 22 | ValueSet | 0220 *Living Arrangement* | THO `v3-LivingArrangement` *LivingArrangement* | *Living Arrangement (v2)* | |
| 23 | ValueSet | 0366 *Local/Remote Control State* | THO `v3-LocalRemoteControlState` *LocalRemoteControlState* | *Local/Remote Control State (v2)* | |
| 24 | ValueSet | 0002 *Marital Status* | THO `v3-MaritalStatus` *MaritalStatus* | *Marital Status (v2)* | |
| 25 | ValueSet | 0520 *Message Waiting Priority* | THO `v3-MessageWaitingPriority` *MessageWaitingPriority* | *Message Waiting Priority (v2)* | |
| 26 | ValueSet | 0395 *Modify Indicator* | THO `v3-ModifyIndicator` *ModifyIndicator* | *Modify Indicator (v2)* | |
| 27 | ValueSet | 0936 *Observation Type* | THO `v3-ObservationType` *ObservationType* | *Observation Type (v2)* | |
| 28 | ValueSet | 0103 *Processing ID* | THO `v3-ProcessingID` *ProcessingID* | *Processing ID (v2)* | |
| 29 | ValueSet | 0207 *Processing Mode* | THO `v3-ProcessingMode` *ProcessingMode* | *Processing Mode (v2)* | |
| 30 | ValueSet | 0091 *Query Priority* | THO `v3-QueryPriority` *QueryPriority* | *Query Priority (v2)* | |
| 31 | ValueSet | 0209 *Relational Operator* | THO `v3-RelationalOperator` *RelationalOperator* | *Relational Operator (v2)* | |
| 32 | ValueSet | 0179 *Response Level* | THO `v3-ResponseLevel` *ResponseLevel* | *Response Level (v2)* | |
| 33 | ValueSet | 0394 *Response Modality* | THO `v3-ResponseModality` *ResponseModality* | *Response Modality (v2)* | |
| 34 | ValueSet | 0162 *Route of Administration* | THO `v3-RouteOfAdministration` *RouteOfAdministration* | *Route of Administration (v2)* | |
| 35 | ValueSet | 0397 *Sequencing* | THO `v3-Sequencing` *Sequencing* | *Sequencing (v2)* | |
| 36 | ValueSet | 0369 *Specimen Role* | THO `specimen-role` *Specimen Role* | *Specimen Role (v2)* | |
| 37 | ValueSet | 0959 *Work Classification ODH* (retired) | THO `v3-WorkClassificationODH` *WorkClassificationODH* | *Work Classification ODH (v2)* | |

## 3. Titles that needed judgement

Where Chapter 2C's table name and the symbolic name disagree, or the current title is broken (typos, `2` suffixes, PHIN VADS names, `VS-` doubled). Confidence: **H** I'm confident; **M** reasonable, but check; **L** I'm guessing, please choose.

| Table | Applies to | Current title(s) | Chapter 2C table name | Proposed | Conf. | Alternatives | Note | Decision |
|---|---|---|---|---|---|---|---|---|
| &mdash; | VS | VS: `hl7VS-genderHarmonyConcepts` |  | **Gender Harmony Concepts** | H |  | No table; prefix dropped. | |
| 0006 | CS + VS | CS: `religion2`<br>VS: `hl7VS-religion2` | Religion | **Religion** | H |  | Drops the '2'; no collision results. | |
| 0085 | CS + VS | CS: `observationResultStatusCodesInterpretation`<br>VS: `hl7VS-observationResultStatus` | Observation Result Status Codes Interpretation | **Observation Result Status** | M | Observation Result Status Codes Interpretation | Chapter's table name is clumsy; CS currently 'Observation Result Status Codes Interpretation'. | |
| 0100 | CS + VS | CS: `invocationEvent`<br>VS: `hl7VS-whenToCharge` | Invocation event | **When to Charge** | L | Invocation Event | Codes say when a charge is triggered (on order, on result...). CS currently 'Invocation Event', VS 'When to Charge'. | |
| 0104 | CS + VS | CS: `versionId`<br>VS: `hl7VS-versionControlTable` | Version ID | **Version ID** | H |  | VS currently 'versionControlTable'. | |
| 0123 | CS + VS | CS: `resultStatus`<br>VS: `hl7VS-resultStatus-Obr` | Result Status | **Result Status** | M | Result Status (OBR) | VS currently 'resultStatus-Obr'. | |
| 0127 | CS + VS | CS: `allergenType`<br>VS: `hl7VS-allergyType` | Allergen Type | **Allergen Type** | L | Allergy Type | Codes are allergy types (drug allergy, food allergy, misc. contraindication), but chapter and CS say 'Allergen Type'. | |
| 0131 | CS + VS | CS: `contactRole2`<br>VS: `hl7VS-contactRole2` | Contact Role | **Contact Role** | H |  | Drops the '2'. | |
| 0148 | CS + VS | CS: `moneyOrPercentageIndicator`<br>VS: `hl7VS-penaltyType` | Money or Percentage Indicator | **Money or Percentage Indicator** | M | Penalty Type | Codes are 'amount' vs 'percentage'. VS currently 'penaltyType'. | |
| 0150 | CS + VS | CS: `certificationPatientType`<br>VS: `hl7VS-precertificationPatientType` | Certification Patient Type | **Precertification Patient Type** | M | Certification Patient Type | VS currently 'precertificationPatientType'; chapter 'Certification Patient Type'. | |
| 0159 | CS + VS | CS: `dietCodeSpecificationType`<br>VS: `hl7VS-dietType` | Diet Code Specification Type | **Diet Code Specification Type** | L | Diet Type; Diet Specification Type | Codes: diet, supplement, preference. | |
| 0163 | CS + VS | CS: `bodySite`<br>VS: `hl7VS-administriveSite` | Body Site | **Body Site** | H |  | VS currently 'administriveSite' (typo). | |
| 0181 | CS + VS | CS: `mfnRecord-levelErrorReturn`<br>VS: `hl7VS-mfnRecode-levelErrorReturn` | MFN Record-level Error Return | **MFN Record-Level Error Return** | H |  | VS currently 'mfnRecode-levelErrorReturn' (typo). | |
| 0185 | CS + VS | CS: `preferredMethodOfContact`<br>VS: `hl7VS-preferredMethodOfContrct` | Preferred Method of Contact | **Preferred Method of Contact** | H |  | VS currently '...Contrct' (typo). | |
| 0191 | CS + VS | CS: `typeOfReferencedData`<br>VS: `hl7VS-typeOfData` | Type of Referenced Data | **Type of Referenced Data** | H |  | VS currently 'typeOfData'. | |
| 0200 | CS + VS | CS: `nameType2`<br>VS: `hl7VS-nameType` | Name Type | **Name Type** | H |  | Drops the '2'. | |
| 0223 | CS + VS | CS: `livingDependency2`<br>VS: `hl7VS-livingDependency` | Living Dependency | **Living Dependency** | H |  | Drops the '2'. | |
| 0227 | VS | VS: `PHVS_ManufacturersOfVaccinesMVX_CDC_NIP` | Manufacturers of Vaccines (code=MVX) | **Manufacturers of Vaccines (MVX)** | H |  | Currently 'PHVS_ManufacturersOfVaccinesMVX_CDC_NIP' (a PHIN VADS name). | |
| 0242 | CS + VS | CS: `primaryObserverQualification`<br>VS: `hl7VS-primaryObserver'sQualification` | Primary Observer's Qualification | **Primary Observer's Qualification** | H |  |  | |
| 0247 | CS + VS | CS: `statusOfEvaluation`<br>VS: `hl7VS-startOfEvaluation` | Status of Evaluation | **Status of Evaluation** | H |  | VS currently 'startOfEvaluation' (typo). | |
| 0270 | CS + VS | CS: `documentType`<br>VS: `hl7VS-reportTypeCode` | Document Type | **Document Type** | H |  | VS currently 'reportTypeCode'. | |
| 0272 | CS + VS | CS: `documentConfidentialityStatus2`<br>VS: `hl7VS-documentConfidentialityStatus` | Document Confidentiality Status | **Document Confidentiality Status** | H |  | Drops the '2'. | |
| 0279 | CS + VS | CS: `allowAppointmentSubstitution`<br>VS: `hl7VS-allowAppointmentSubstitution` | Allow Substitution Codes | **Allow Appointment Substitution** | H |  | Tentative rename, already applied. | |
| 0292 | VS | VS: `PHVS_VaccinesAdministeredCVX_CDC_NIP` | Vaccines Administered | **Vaccines Administered (CVX)** | H |  | Currently 'PHVS_VaccinesAdministeredCVX_CDC_NIP'. | |
| 0298 | CS + VS | CS: `cpRangeType`<br>VS: `hl7VS-rangeType` | CP Range Type | **CP Range Type** | H |  | CP is the data type. | |
| 0324 | CS + VS | CS: `locationCharacteristic`<br>VS: `hl7VS-locationCharacteristicId` | Location Characteristic ID | **Location Characteristic** | M | Location Characteristic ID | 'ID' is the field, not the concepts. | |
| 0325 | CS + VS | CS: `locationRelationship`<br>VS: `hl7VS-locationRelationshipId` | Location Relationship ID | **Location Relationship** | M | Location Relationship ID | Same reasoning as 0324. | |
| 0332 | CS + VS | CS: `sourceType`<br>VS: `hl7VS-networkSourceType` | Source Type | **Network Source Type** | L | Source Type | Codes: initiator, acceptor. VS currently 'networkSourceType'. | |
| 0334 | CS + VS | CS: `disabilityInformationRelationship`<br>VS: `hl7VS-disabledPerson` | Disabled Person Code | **Disabled Person** | L | Disability Information Relationship | Codes are who is disabled: patient, guarantor, insured, associated party. | |
| 0376 | CS + VS | CS: `specialHandling`<br>VS: `hl7VS-specialHandlingConsiderations` | Special Handling Code | **Special Handling Considerations** | M | Special Handling |  | |
| 0377 | CS + VS | CS: `environmentalFactors`<br>VS: `hl7VS-otherEnvironmentalFactors` | Other Environmental Factors | **Other Environmental Factors** | M | Environmental Factors |  | |
| 0415 | CS + VS | CS: `drgTransferType`<br>VS: `hl7VS-drgTransferType` | Transfer Type | **DRG Transfer Type** | H |  | More specific than the chapter's 'Transfer Type'. | |
| 0422 | CS + VS | CS: `triageType`<br>VS: `hl7VS-triageCode` | Triage Code | **Triage** | L | Triage Type; Triage Category | Codes: non-acute, acute, urgent, severe, dead on arrival... | |
| 0425 | CS + VS | CS: `newbornType`<br>VS: `hl7VS-newbornCode` | Newborn Code | **Newborn Type** | M | Newborn | Codes: born in facility, transfer in, born en route... | |
| 0430 | CS + VS | CS: `arrivalMode`<br>VS: `hl7VS-modeOfArrivalCode` | Mode of Arrival Code | **Mode of Arrival** | H |  |  | |
| 0431 | CS + VS | CS: `recreationalDrugType`<br>VS: `hl7VS-recreationalDrugUseCode` | Recreational Drug Use Code | **Recreational Drug Use** | M | Recreational Drug Type |  | |
| 0442 | CS + VS | CS: `locationServiceType`<br>VS: `hl7VS-locationServiceCode` | Location Service Code | **Location Service Type** | M | Location Service | Codes: diagnostic, emergency, primary care, therapeutic. | |
| 0443 | CS + VS | CS: `providerInvolvementRole`<br>VS: `hl7VS-providerInvolvementRole` | Provider Role | **Provider Involvement Role** | H |  | Tentative rename, already applied. | |
| 0468 | CS + VS | CS: `paymentAdjustmentInformation`<br>VS: `hl7VS-paymentAdjustmentCode` | Payment Adjustment Code | **Payment Adjustment** | M | Payment Adjustment Information |  | |
| 0478 | CS + VS | CS: `localFormularyStatus`<br>VS: `hl7VS-localFormularyStatus` | Formulary Status | **Local Formulary Status** | H |  | Tentative rename, already applied. | |
| 0489 | CS + VS | CS: `risks`<br>VS: `hl7VS-riskCodes` | Risk Codes | **Risk** | H |  | CS currently 'risks', VS 'riskCodes'. | |
| 0517 | CS + VS | CS: `informInstructions`<br>VS: `hl7VS-informPersonCode` | Inform Person Code | **Inform Person** | M | Inform Instructions | Codes: inform patient, do not inform family... | |
| 0534 | CS + VS | CS: `clergyNotificationType`<br>VS: `hl7VS-notifyClergyCode` | Notify Clergy Code | **Notify Clergy** | M | Clergy Notification Type | Codes: yes, no, last rites only, other. | |
| 0535 | CS + VS | CS: `signatureType`<br>VS: `hl7VS-signatureCode` | Signature Code | **Signature Type** | L | Signature | Codes describe which signature/authorization is on file. | |
| 0625 | CS + VS | CS: `itemAvailability`<br>VS: `hl7VS-itemAvailability` | Item Status Codes | **Item Availability** | H |  | Tentative rename, already applied. | |
| 0719 | VS | VS: `InformationSensitivityPolicy` | Access Restriction Reason Code | **Access Restriction Reason** | M | Information Sensitivity Policy | Retired; current title collides with the v3 value set. | |
| 0739 | CS + VS | CS: `drgStatusPatient`<br>VS: `hl7VS-statusPatient` | DRG Status Patient | **DRG Status Patient** | H |  | Keeps the DRG Status family consistent. | |
| 0755 | CS + VS | CS: `drgstatusWeightAtBirth`<br>VS: `hl7VS-statusWeightAtBirth` | Status Weight At Birth | **DRG Status Weight at Birth** | H |  | Currently 'drgstatusWeightAtBirth'. | |
| 0757 | CS + VS | CS: `drgStatusRespirationMinutes`<br>VS: `hl7VS-statusRespirationMinutes` | DRG Status Respiration Minutes | **DRG Status Respiration Minutes** | H |  |  | |
| 0759 | CS + VS | CS: `drgstatusAdmission`<br>VS: `hl7VS-statusAdmission` | Status Admission | **DRG Status Admission** | H |  | Currently 'drgstatusAdmission'. | |
| 0895 | VS | VS: `hl7VS-presentOnAdmission(poa)Indicator` | Present On Admission (POA) Indicator | **Present on Admission (POA) Indicator** | H |  |  | |
| 0906 | CS + VS | CS: `actpriority`<br>VS: `hl7VS-actpriority` | ActPriority | **Act Priority** | H |  | Currently 'actpriority'. | |
| 0916 | CS + VS | CS: `relevantClincialInformation`<br>VS: `hl7VS-relevantClincialInformation` | Relevant Clinicial Information | **Relevant Clinical Information** | H |  | Both sources misspell 'Clinical'. | |
| 0936 | CS + VS | CS: `observationType`<br>VS: `hl7VS-VS-observationType` | Observation Type | **Observation Type** | H |  | VS currently 'hl7VS-VS-observationType'. | |
| 0937 | CS + VS | CS: `observationSubtype`<br>VS: `hl7VS-VS-observationSubtype` | Observation Sub-Type | **Observation Subtype** | H |  |  | |
| 0938 | CS + VS | CS: `collectionEvent`<br>VS: `hl7VS-VS-collectionEvent` | Collection Event/Process Step Limit | **Collection Event/Process Step Limit** | L | Collection Event |  | |
| 0939 | CS + VS | CS: `communicationLocation`<br>VS: `hl7VS-VS-communicationLocation` | Communication Location | **Communication Location** | H |  |  | |
| 0940 | CS + VS | CS: `limitationTypeCode`<br>VS: `hl7VS-VS-limitationTypeCode` | Limitation Type Codes | **Limitation Type** | M | Limitation Type Code; Limitation Type Codes | Code/Codes question applies. | |
| 0942 | CS + VS | CS: `equipmentStateIndicator`<br>VS: `V2 Table 0942 Version Master` | Equipment State Indicator Type Code | **Equipment State Indicator** | H |  | VS currently 'V2 Table 0942 Version Master'. | |
| 0948 | CS + VS | CS: `v2CS-relationshipType`<br>VS: `hl7VS-relationshipType` | Relationship Type | **Relationship Type** | H |  | CS currently 'v2CS-relationshipType'. | |
| 0952 | VS | VS: `Confidentiality` | Confidentiality Classification | **Confidentiality Classification** | H |  | Retired; current title collides with 0907 and v3. | |
| 0955 | VS | VS: `PHVS_Industry_CDC_Census2010` | Industry | **Industry (CDC Census 2010)** | H |  | Currently 'PHVS_Industry_CDC_Census2010'. | |
| 0958 | VS | VS: `PHVS_Occupation_CDC_Census2010` | Occupation | **Occupation (CDC Census 2010)** | H |  | Currently 'PHVS_Occupation_CDC_Census2010'. | |
| 0962 | VS | VS: `FHIRdeviceStatus` | Device Status | **FHIR Device Status** | H |  | Currently 'FHIRdeviceStatus'. | |

## 4. Titles that end in singular "Code"

61 resources. The partner is the other resource of the same table. You said 0008 should align both on the singular; the open question is the general rule: singular *Code*, plural *Codes*, or neither.

| Table | Resource | Current title | Partner's current title | Chapter 2C table name | Decision |
|---|---|---|---|---|---|
| 0008 | VS | `hl7VS-acknowledgmentCode` | `acknowledgmentCodes` | Acknowledgment code | |
| 0130 | VS | `hl7VS-visitUserCode` | `visitUserCodes` | Visit User Code | |
| 0175 | VS | `hl7VS-masterFileIdentifierCode` | `masterFileIdentifierCodes` | Master File Identifier Code | |
| 0177 | VS | `hl7VS-confidentialityCode` | `confidentialityCodes` | Confidentiality Code | |
| 0178 | VS | `hl7VS-file-levelEventCode` | `file-levelEvent` | File Level Event Code | |
| 0180 | CS | `masterfileActionCode` | `hl7VS-masterfileActionCode` | Masterfile Action Code | |
| 0180 | VS | `hl7VS-masterfileActionCode` | `masterfileActionCode` | Masterfile Action Code | |
| 0201 | VS | `hl7VS-telecommunicationUseCode` | `telecommunicationUse` | Telecommunication Use Code | |
| 0206 | VS | `hl7VS-segmentActionCode` | `segmentAction` | Segment Action Code | |
| 0214 | VS | `hl7VS-specialProgramCode` | `specialProgram` | Special Program Code | |
| 0215 | VS | `hl7VS-publicityCode` | `publicity` | Publicity Code | |
| 0216 | VS | `hl7VS-patientStatusCode` | `patientStatus` | Patient Status Code | |
| 0217 | VS | `hl7VS-visitPriorityCode` | `visitPriority` | Visit Priority Code | |
| 0270 | VS | `hl7VS-reportTypeCode` | `documentType` | Document Type | |
| 0339 | VS | `hl7VS-advancedBeneficiaryNoticeCode` | `advancedBeneficiaryNotice` | Advanced Beneficiary Notice Code | |
| 0350 | VS | `hl7VS-occurrenceCode` | &mdash; | Occurrence Code | |
| 0398 | VS | `hl7VS-continuationStyleCode` | `continuationStyle` | Continuation Style Code | |
| 0417 | VS | `hl7VS-tissueTypeCode` | `tissueType` | Tissue Type Code | |
| 0421 | VS | `hl7VS-severityOfIllnessCode` | `severityOfIllness` | Severity of Illness Code | |
| 0422 | VS | `hl7VS-triageCode` | `triageType` | Triage Code | |
| 0423 | VS | `hl7VS-caseCategoryCode` | `caseCategory` | Case Category Code | |
| 0424 | VS | `hl7VS-gestationCategoryCode` | `gestationCategory` | Gestation Category Code | |
| 0425 | VS | `hl7VS-newbornCode` | `newbornType` | Newborn Code | |
| 0426 | VS | `hl7VS-bloodProductCode` | `bloodProduct` | Blood Product Code | |
| 0427 | VS | `hl7VS-riskManagementIncidentCode` | `riskManagementIncident` | Risk Management Incident Code | |
| 0428 | VS | `hl7VS-incidentTypeCode` | `incidentType` | Incident Type Code | |
| 0429 | VS | `hl7VS-productionClassCode` | `productionClass` | Production Class Code | |
| 0430 | VS | `hl7VS-modeOfArrivalCode` | `arrivalMode` | Mode of Arrival Code | |
| 0431 | VS | `hl7VS-recreationalDrugUseCode` | `recreationalDrugType` | Recreational Drug Use Code | |
| 0432 | VS | `hl7VS-admissionLevelOfCareCode` | `admissionLevelOfCare` | Admission Level of Care Code | |
| 0433 | VS | `hl7VS-precautionCode` | `precaution` | Precaution Code | |
| 0434 | VS | `hl7VS-patientConditionCode` | `patientCondition` | Patient Condition Code | |
| 0435 | VS | `hl7VS-advanceDirectiveCode` | `advanceDirective` | Advance Directive Code | |
| 0436 | VS | `hl7VS-sensitivityToCausativeAgentCode` | `sensitivityToCausativeAgent` | Sensitivity to Causative Agent Code | |
| 0437 | VS | `hl7VS-alertDeviceCode` | `alertDevice` | Alert Device Code | |
| 0442 | VS | `hl7VS-locationServiceCode` | `locationServiceType` | Location Service Code | |
| 0445 | VS | `hl7VS-identityReliabilityCode` | `identityReliability` | Identity Reliability Code | |
| 0457 | VS | `hl7VS-overallClaimDispositionCode` | `overallClaimDisposition` | Overall Claim Disposition Code | |
| 0458 | VS | `hl7VS-OCEEditCode` | &mdash; | OCE Edit Code | |
| 0459 | VS | `hl7VS-reimbursementActionCode` | &mdash; | Reimbursement Action Code | |
| 0460 | VS | `hl7VS-denialOrRejectionCode` | &mdash; | Denial or Rejection Code | |
| 0466 | VS | `hl7VS-ambulatoryPaymentClassificationCode` | `ambulatoryPaymentClassification` | Ambulatory Payment Classification Code | |
| 0467 | VS | `hl7VS-modifierEditCode` | &mdash; | Modifier Edit Code | |
| 0468 | VS | `hl7VS-paymentAdjustmentCode` | `paymentAdjustmentInformation` | Payment Adjustment Code | |
| 0469 | VS | `hl7VS-packagingStatusCode` | `packagingStatus` | Packaging Status Code | |
| 0470 | VS | `hl7VS-reimbursementTypeCode` | `reimbursementType` | Reimbursement Type Code | |
| 0504 | VS | `hl7VS-sequenceConditionCode` | `sequenceCondition` | Sequence Condition Code | |
| 0517 | VS | `hl7VS-informPersonCode` | `informInstructions` | Inform Person Code | |
| 0534 | VS | `hl7VS-notifyClergyCode` | `clergyNotificationType` | Notify Clergy Code | |
| 0535 | VS | `hl7VS-signatureCode` | `signatureType` | Signature Code | |
| 0540 | VS | `hl7VS-inactiveReasonCode` | `inactiveReason` | Inactive Reason Code | |
| 0553 | VS | `hl7VS-invoiceControlCode` | `invoiceControl` | Invoice Control Code | |
| 0564 | VS | `hl7VS-adjustmentCategoryCode` | `adjustmentCategory` | Adjustment Category Code | |
| 0565 | VS | `hl7VS-providerAdjustmentReasonCode` | `providerAdjustmentReason` | Provider Adjustment Reason Code | |
| 0570 | VS | `hl7VS-paymentMethodCode` | `paymentMethod` | Payment Method Code | |
| 0615 | VS | `hl7VS-userAuthenticationCredentialTypeCode` | `userAuthenticationCredentialType` | User Authentication Credential Type Code | |
| 0618 | VS | `hl7VS-protectionCode` | `protection` | Protection Code | |
| 0921 | VS | `hl7VS-certificationTypeCode` | `certificationType` | Certification Type Code | |
| 0922 | VS | `hl7VS-certificationCategoryCode` | `certificationCategory` | Certification Category Code | |
| 0940 | CS | `limitationTypeCode` | `hl7VS-VS-limitationTypeCode` | Limitation Type Codes | |
| 0940 | VS | `hl7VS-VS-limitationTypeCode` | `limitationTypeCode` | Limitation Type Codes | |

## Appendix

Every proposed title, all 820: [`review_titles_full.md`](review_titles_full.md).
