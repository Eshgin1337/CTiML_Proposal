# Renaming audit

Every docstring mention of the entry name or a parameter. `renamed` = substituted; `kept` = left as an English word (rule in scripts/code_generation_scripts/build_renamed_inputs.py).

## Letter collisions

```
{
 "HumanEval_144": {
  "mapping": {
   "x": "e",
   "n": "g"
  },
  "letters_already_used": [
   "a",
   "b",
   "c",
   "d"
  ]
 }
}
```

## Kept mentions (247)

| row | action | name | context |
|---|---|---|---|
| HumanEval_0__orig | kept | `numbers` → `numbers` | """ Check if in given list of numbers, are any two numbers clo |
| HumanEval_0__orig | kept | `numbers` → `numbers` | given list of numbers, are any two numbers closer to each other tha |
| HumanEval_0__orig | kept | `threshold` → `threshold` | loser to each other than⏎    given threshold.⏎    >>> has_close_eleme |
| HumanEval_0__p1 | kept | `threshold` → `threshold` |  within a specified risk tolerance threshold of each other, indicatin |
| HumanEval_0__p1 | kept | `threshold` → `threshold` | ifference is less than the defined threshold value.⏎    ⏎    >>>has_c |
| HumanEval_0__p2 | kept | `threshold` → `threshold` | less than the established clinical threshold, indicating they belong  |
| HumanEval_0__p2 | kept | `threshold` → `threshold` |  list of patient risk scores and a threshold value, identify if there |
| HumanEval_0__p2 | kept | `threshold` → `threshold` | ence is smaller than the specified threshold.⏎    ⏎    >>>has_close_e |
| HumanEval_0__p3 | kept | `threshold` → `threshold` | s than the minimum safe separation threshold. The threshold represent |
| HumanEval_0__p3 | kept | `threshold` → `threshold` | mum safe separation threshold. The threshold represents the minimum r |
| HumanEval_0__p4 | kept | `threshold` → `threshold` | less than the established clinical threshold, which could indicate th |
| HumanEval_0__p4 | kept | `threshold` → `threshold` |  list of patient risk scores and a threshold value representing the m |
| HumanEval_0__p4 | kept | `threshold` → `threshold` | are closer to each other than this threshold.⏎    ⏎    >>>has_close_e |
| HumanEval_0__p5 | kept | `threshold` → `threshold` | milar than a predefined suspicious threshold, which could indicate po |
| HumanEval_0__p5 | kept | `threshold` → `threshold` | itting or fraudulent behavior. The threshold represents the minimum d |
| HumanEval_2__orig | kept | `number` → `number` | "" Given a positive floating point number, it can be decomposed in |
| HumanEval_2__orig | kept | `number` → `number` | largest integer smaller than given number) and decimals⏎    (lefto |
| HumanEval_2__orig | kept | `number` → `number` |     Return the decimal part of the number.⏎    >>> truncate_number |
| HumanEval_2__p3 | kept | `number` → `number` |  student's test score as a decimal number, create a function that  |
| HumanEval_3__orig | kept | `operations` → `operations` | n a list of deposit and withdrawal operations on a bank account that s |
| HumanEval_4__orig | kept | `numbers` → `numbers` | """ For a given list of input numbers, calculate Mean Absolute |
| HumanEval_10__orig | kept | `string` → `string` | ndrome that begins with a supplied string.⏎    Algorithm idea is s |
| HumanEval_10__orig | kept | `string` → `string` | nd the longest postfix of supplied string that is a palindrome.⏎   |
| HumanEval_10__orig | kept | `string` → `string` | me.⏎    - Append to the end of the string reverse of a string pref |
| HumanEval_10__orig | kept | `string` → `string` | the end of the string reverse of a string prefix that comes before |
| HumanEval_12__orig | kept | `strings` → `strings` | """ Out of list of strings, return the longest one. |
| HumanEval_12__orig | kept | `strings` → `strings` |  first one in case of multiple⏎    strings of the same length. Retu |
| HumanEval_12__orig | kept | `longest` → `longest` | Out of list of strings, return the longest one. Return the first on |
| HumanEval_12__p1 | kept | `longest` → `longest` | n system, you need to identify the longest user post from a queue o |
| HumanEval_12__p1 | kept | `longest` → `longest` | of text posts, find and return the longest post, as longer content  |
| HumanEval_12__p3 | kept | `longest` → `longest` | y finding the description with the longest character count. If mult |
| HumanEval_12__p4 | kept | `longest` → `longest` | hould select the resource with the longest title, as it typically i |
| HumanEval_16__orig | kept | `string` → `string` | """ Given a string, find out how many disti |
| HumanEval_18__orig | kept | `string` → `string` | tring can be found in the original string. Count overlaping cases. |
| HumanEval_18__orig | kept | `substring` → `substring` | """ Find how many times a given substring can be found in the orig |
| HumanEval_19__orig | kept | `numbers` → `numbers` | 'nine'.⏎    Return the string with numbers sorted from smallest to  |
| HumanEval_19__p5 | kept | `numbers` → `numbers` | patient arrivals using written-out numbers from 'zero' to 'nine' (e |
| HumanEval_19__p5 | kept | `numbers` → `numbers` |  space-separated string of written numbers representing hourly pati |
| HumanEval_19__p5 | kept | `numbers` → `numbers` | ient arrivals and returns the same numbers sorted in ascending orde |
| HumanEval_20__orig | kept | `numbers` → `numbers` | """ From a supplied list of numbers (of length at least two) |
| HumanEval_21__orig | kept | `numbers` → `numbers` | """ Given list of numbers (of at least two element |
| HumanEval_26__p2 | kept | `numbers` → `numbers` |  counts, remove all patient volume numbers that have occurred multi |
| HumanEval_27__orig | kept | `string` → `string` | """ For a given string, flip lowercase characte |
| HumanEval_27__p1 | kept | `string` → `string` | e of each character in the message string, where uppercase letters |
| HumanEval_27__p3 | kept | `string` → `string` | ppercase. Given a status indicator string, write a function that i |
| HumanEval_27__p5 | kept | `string` → `string` |  takes a patient record identifier string and converts all lowerca |
| HumanEval_29__orig | kept | `strings` → `strings` | """ Filter an input list of strings only for ones that start |
| HumanEval_29__orig | kept | `prefix` → `prefix` | y for ones that start with a given prefix.⏎    >>> filter_by_prefi |
| HumanEval_29__p1 | kept | `prefix` → `prefix` | es start with the designated track prefix. For example, filtering  |
| HumanEval_29__p1 | kept | `prefix` → `prefix` | or example, filtering modules with prefix "MATH" would return all  |
| HumanEval_29__p3 | kept | `prefix` → `prefix` | ic zone or priority classification prefix to help dispatchers quic |
| HumanEval_29__p3 | kept | `prefix` → `prefix` |  with the specified classification prefix.⏎    ⏎    >>>filter_by_p |
| HumanEval_29__p4 | kept | `prefix` → `prefix` | zone based on their route category prefix. The route identifiers f |
| HumanEval_29__p4 | kept | `prefix` → `prefix` | rdized naming convention where the prefix indicates the geographic |
| HumanEval_44__orig | kept | `base` → `base` | """Change numerical base of input number x to bas |
| HumanEval_44__orig | kept | `base` → `base` | entation after the conversion.⏎    base numbers are less than 10 |
| HumanEval_44__p1 | kept | `base` → `base` | in decimal format and the required base format used by the legac |
| HumanEval_44__p1 | kept | `base` → `base` | the vehicle count to the specified base format. The legacy syste |
| HumanEval_44__p1 | kept | `base` → `base` |  The legacy system only works with base numbers less than 10 for |
| HumanEval_44__p2 | kept | `base` → `base` |  number and the required numerical base format of the receiving  |
| HumanEval_44__p2 | kept | `base` → `base` | uivalent representation in the new base format. The target base  |
| HumanEval_44__p2 | kept | `base` → `base` | in the new base format. The target base format will always be le |
| HumanEval_44__p3 | kept | `base` → `base` |  number and the required numerical base system of the target pla |
| HumanEval_44__p3 | kept | `base` → `base` |  of the target platform (where the base is always less than 10), |
| HumanEval_44__p3 | kept | `base` → `base` | nt representation in the specified base. The converted identifie |
| HumanEval_44__p4 | kept | `base` → `base` | cal answer into a different number base to evaluate their unders |
| HumanEval_44__p4 | kept | `base` → `base` | d convert it to a specified target base between 2 and 9. The con |
| HumanEval_44__p5 | kept | `base` → `base` | t as specified by the department's base number system. The conve |
| HumanEval_44__p5 | kept | `base` → `base` | toring equipment. The department's base system will always be le |
| HumanEval_51__p1 | kept | `text` → `text` | e and removing all vowels from the text, leaving only consonant  |
| HumanEval_51__p1 | kept | `text` → `text` | s. The function should process any text input and maintain spaci |
| HumanEval_51__p2 | kept | `text` → `text` | """⏎    Design a text simplification function  |
| HumanEval_51__p3 | kept | `text` → `text` | pecial characters or spaces in the text while eliminating all vo |
| HumanEval_51__p4 | kept | `text` → `text` | ment system that processes student text submissions by removing  |
| HumanEval_51__p4 | kept | `text` → `text` | removing all vowels from the input text, helping students unders |
| HumanEval_51__p4 | kept | `text` → `text` | function should accept any written text submission and return th |
| HumanEval_51__p4 | kept | `text` → `text` | ext submission and return the same text with all vowels (a, e, i |
| HumanEval_58__orig | kept | `common` → `common` | """Return sorted unique common elements for two lists.⏎ |
| HumanEval_58__p3 | kept | `common` → `common` | vior. The resulting sorted list of common transaction amounts will |
| HumanEval_62__orig | kept | `derivative` → `derivative` | x + xs[2] * x^2 + ....⏎     Return derivative of this polynomial in th |
| HumanEval_62__p1 | kept | `derivative` → `derivative` | ent a function that calculates the derivative of these engagement weig |
| HumanEval_62__p1 | kept | `derivative` → `derivative` | e of these engagement weights. The derivative will help determine how  |
| HumanEval_62__p1 | kept | `derivative` → `derivative` | mendations accordingly. Return the derivative as a new array of coeffi |
| HumanEval_62__p1 | kept | `derivative` → `derivative` |  constant term becomes zero in the derivative.⏎    ⏎    >>>derivative( |
| HumanEval_62__p2 | kept | `derivative` → `derivative` |  different connection levels. This derivative will help identify which |
| HumanEval_62__p4 | kept | `derivative` → `derivative` |  mathematically represented as the derivative of the original polynomi |
| HumanEval_62__p4 | kept | `derivative` → `derivative` | t of the corresponding term in the derivative. This derivative polynom |
| HumanEval_62__p4 | kept | `derivative` → `derivative` | nding term in the derivative. This derivative polynomial will help det |
| HumanEval_62__p4 | kept | `derivative` → `derivative` | turns a new array representing the derivative coefficients that will b |
| HumanEval_62__p5 | kept | `derivative` → `derivative` |  the instantaneous rate of change (derivative) of the original vital s |
| HumanEval_62__p5 | kept | `derivative` → `derivative` | he same polynomial structure. This derivative model will help healthca |
| HumanEval_65__orig | kept | `shift` → `shift` | """Circular shift the digits of the intege |
| HumanEval_65__orig | kept | `shift` → `shift` | shift the digits of the integer x, shift the digits right by shif |
| HumanEval_65__p1 | kept | `shift` → `shift` | for peak traffic optimization. The shift value represents how man |
| HumanEval_65__p1 | kept | `shift` → `shift` | reaching the end. If the requested shift amount exceeds the total |
| HumanEval_65__p3 | kept | `shift` → `shift` | nce by performing a circular right shift of their digits. Given a |
| HumanEval_65__p3 | kept | `shift` → `shift` | a patient's MRN and a standardized shift value, create the transf |
| HumanEval_65__p3 | kept | `shift` → `shift` | ht by the specified amount. If the shift value exceeds the number |
| HumanEval_65__p4 | kept | `shift` → `shift` | e. Given a patient ID number and a shift value, perform a circula |
| HumanEval_65__p4 | kept | `shift` → `shift` | ft value, perform a circular right shift on the ID's digits and r |
| HumanEval_65__p4 | kept | `shift` → `shift` | reformatted ID as a string. If the shift value exceeds the number |
| HumanEval_65__p5 | kept | `shift` → `shift` | ation factor. The algorithm should shift the digits of the transa |
| HumanEval_68__orig | kept | `pluck` → `pluck` |  integer nodes⏎    your task is to pluck one of the nodes and ret |
| HumanEval_79__orig | kept | `decimal` → `decimal` | """You will be given a number in decimal form and your task is to |
| HumanEval_79__p1 | kept | `decimal` → `decimal` |  needs to transform each student's decimal answer into its binary e |
| HumanEval_79__p3 | kept | `decimal` → `decimal` | udent. Your function should take a decimal achievement score as inp |
| HumanEval_79__p4 | kept | `decimal` → `decimal` | e hospital's database has a unique decimal identifier that must be  |
| HumanEval_79__p4 | kept | `decimal` → `decimal` | function that takes a medication's decimal identifier and returns i |
| HumanEval_79__p5 | kept | `decimal` → `decimal` | r maintenance alerts by converting decimal sensor values into a spe |
| HumanEval_79__p5 | kept | `decimal` → `decimal` | ary format. The system must take a decimal sensor reading and trans |
| HumanEval_81__orig | kept | `grades` → `grades` | er and the teacher has to give the grades⏎    to students. The tea |
| HumanEval_81__orig | kept | `grades` → `grades` | n that can output a list of letter grades using the following tabl |
| HumanEval_81__p2 | kept | `grades` → `grades` | dicators into corresponding letter grades that will help flag diff |
| HumanEval_81__p2 | kept | `grades` → `grades` | . The system will use these letter grades to categorize students i |
| HumanEval_81__p2 | kept | `grades` → `grades` | ts into different risk tiers, with grades below C+ typically trigg |
| HumanEval_81__p2 | kept | `grades` → `grades` | formance, and the resulting letter grades will create a temporal v |
| HumanEval_81__p2 | kept | `grades` → `grades` | rade assignment. The output letter grades will be used in automate |
| HumanEval_81__p3 | kept | `grades` → `grades` | ages (GPAs) to standardized letter grades for academic transcripts |
| HumanEval_81__p3 | kept | `grades` → `grades` | es into their corresponding letter grades. The function must proce |
| HumanEval_81__p3 | kept | `grades` → `grades` | usly and return an array of letter grades in the same order as the |
| HumanEval_81__p3 | kept | `grades` → `grades` | ive. The system should process the grades without modifying the or |
| HumanEval_81__p3 | kept | `grades` → `grades` | s to large class sizes. All letter grades must be returned in the  |
| HumanEval_81__p4 | kept | `grades` → `grades` | e metrics into standardized letter grades for academic records. Th |
| HumanEval_81__p4 | kept | `grades` → `grades` | cal GPAs into corresponding letter grades following a standardized |
| HumanEval_81__p4 | kept | `grades` → `grades` |  4.0 and assign appropriate letter grades from A+ to E. The letter |
| HumanEval_81__p4 | kept | `grades` → `grades` | rn a corresponding array of letter grades. The system should maint |
| HumanEval_81__p4 | kept | `grades` → `grades` | n an array of corresponding letter grades based on these threshold |
| HumanEval_81__p5 | kept | `grades` → `grades` | nce metrics into meaningful letter grades to provide clear feedbac |
| HumanEval_81__p5 | kept | `grades` → `grades` | t these numerical GPAs into letter grades.⏎⏎The platform needs to  |
| HumanEval_81__p5 | kept | `grades` → `grades` | ction that converts GPAs to letter grades using the following scal |
| HumanEval_81__p5 | kept | `grades` → `grades` | rn a corresponding array of letter grades, maintaining the order o |
| HumanEval_81__p5 | kept | `grades` → `grades` | automated system uses these letter grades to adjust the complexity |
| HumanEval_82__orig | kept | `string` → `string` | """Write a function that takes a string and returns True if the  |
| HumanEval_82__orig | kept | `string` → `string` | s a string and returns True if the string⏎    length is a prime nu |
| HumanEval_85__orig | kept | `add` → `add` |  a non-empty list of integers lst. add the even elements that a |
| HumanEval_93__orig | kept | `message` → `message` | ⏎    Write a function that takes a message, and encodes in such a ⏎ |
| HumanEval_93__orig | kept | `message` → `message` | s, replaces all vowels in ⏎    the message with the letter that app |
| HumanEval_97__p4 | kept | `multiply` → `multiply` | action amount. The function should multiply these two single digits  |
| HumanEval_97__p5 | kept | `multiply` → `multiply` | ssment scores. The function should multiply only the rightmost digit |
| HumanEval_99__orig | kept | `value` → `value` |     Create a function that takes a value (string) representing a  |
| HumanEval_99__p1 | kept | `value` → `value` | hould round to the larger absolute value to ensure conservative f |
| HumanEval_99__p4 | kept | `value` → `value` | challenging level (higher absolute value) to encourage growth. Fo |
| HumanEval_110__orig | kept | `exchange` → `exchange` | ether it is possible to perform an exchange of elements⏎    between  |
| HumanEval_110__orig | kept | `exchange` → `exchange` | and lst2.⏎    If it is possible to exchange elements between the lst |
| HumanEval_110__p2 | kept | `exchange` → `exchange` | determine whether it's possible to exchange routes between the prima |
| HumanEval_110__p3 | kept | `exchange` → `exchange` | ank, determine if it's possible to exchange questions between these  |
| HumanEval_110__p3 | kept | `exchange` → `exchange` | sts of difficulty ratings, and the exchange process should consider  |
| HumanEval_115__p1 | kept | `grid` → `grid` |  over time. The system generates a grid where each row represent |
| HumanEval_115__p1 | kept | `grid` → `grid` | onitoring data is represented as a grid where each row correspon |
| HumanEval_115__p1 | kept | `capacity` → `capacity` | eeded (1) or not (0). The provider capacity represents how many crit |
| HumanEval_115__p2 | kept | `capacity` → `capacity` | he investigation team's processing capacity per cycle, determine the |
| HumanEval_115__p2 | kept | `capacity` → `capacity` | transaction points. The processing capacity per cycle can range from |
| HumanEval_115__p3 | kept | `capacity` → `capacity` | ed while respecting the processing capacity per batch. The solution  |
| HumanEval_115__p4 | kept | `capacity` → `capacity` | er follow-up session, with a fixed capacity limit per session. Given |
| HumanEval_115__p4 | kept | `capacity` → `capacity` | an only handle up to the specified capacity of risk factors per sess |
| HumanEval_115__p4 | kept | `capacity` → `capacity` |  exceed 100 time units. The team's capacity to handle risk factors i |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | ppointment, defined as the service capacity. When scheduling mainten |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | al servicing is allowed within the capacity limits. Given the mainte |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | ntenance matrix and service center capacity, determine the minimum n |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | r readings, and the service center capacity will be between 1 and 10 |
| HumanEval_118__orig | kept | `word` → `word` | """You are given a word. Your task is to find th |
| HumanEval_118__orig | kept | `word` → `word` | sonants from the right side of the word (case sensitive).⏎    ⏎  |
| HumanEval_118__p2 | kept | `word` → `word` | appears at the start or end of the word. This analysis helps in  |
| HumanEval_120__orig | kept | `maximum` → `maximum` | ted list ⏎    of length k with the maximum k numbers in arr.⏎⏎    E |
| HumanEval_124__orig | kept | `date` → `date` | a function which validates a given date string and⏎    returns T |
| HumanEval_124__orig | kept | `date` → `date` | string and⏎    returns True if the date is valid otherwise False |
| HumanEval_124__orig | kept | `date` → `date` |  is valid otherwise False.⏎    The date is valid if all of the f |
| HumanEval_124__orig | kept | `date` → `date` | ng rules are satisfied:⏎    1. The date string is not empty.⏎    |
| HumanEval_124__orig | kept | `date` → `date` | an 1 or higher than 12.⏎    4. The date should be in the format: |
| HumanEval_124__p1 | kept | `date` → `date` | ng system, you need to implement a date validation function that |
| HumanEval_124__p1 | kept | `date` → `date` |  validation rules require that the date string must not be empty |
| HumanEval_124__p1 | kept | `date` → `date` | The month value in the transaction date must be between 1 and 12 |
| HumanEval_124__p1 | kept | `date` → `date` |  function must maintain consistent date formatting across all tr |
| HumanEval_124__p2 | kept | `date` → `date` | must verify that a given admission date string follows the hospi |
| HumanEval_124__p2 | kept | `date` → `date` | ollows the hospital's standardized date format (mm-dd-yyyy) and  |
| HumanEval_124__p2 | kept | `date` → `date` |  calendar values. For an admission date to be considered valid,  |
| HumanEval_124__p2 | kept | `date` → `date` | it must meet several criteria: the date string must not be empty |
| HumanEval_124__p2 | kept | `date` → `date` | ust fall between 1 and 12, and the date components must be separ |
| HumanEval_124__p2 | kept | `date` → `date` | hould return True if the admission date meets all validation cri |
| HumanEval_124__p3 | kept | `date` → `date` | d verify whether a given discharge date string is valid and retu |
| HumanEval_124__p3 | kept | `date` → `date` | ng is valid and return True if the date is valid, or False other |
| HumanEval_124__p3 | kept | `date` → `date` | d, or False otherwise. A discharge date is considered valid when |
| HumanEval_124__p3 | kept | `date` → `date` | all of the following criteria: the date string must not be empty |
| HumanEval_124__p3 | kept | `date` → `date` | ll between 1 and 12. The discharge date must strictly follow the |
| HumanEval_124__p3 | kept | `date` → `date` | h combinations, will result in the date being marked as invalid. |
| HumanEval_124__p4 | kept | `date` → `date` | ou need to implement a transaction date validator to identify po |
| HumanEval_124__p4 | kept | `date` → `date` | ator must examine each transaction date and return True for legi |
| HumanEval_124__p4 | kept | `date` → `date` | se for invalid ones. A transaction date is considered valid only |
| HumanEval_124__p4 | kept | `date` → `date` |  between 1 and 12. The transaction date must strictly follow the |
| HumanEval_124__p4 | kept | `date` → `date` | nations, will flag the transaction date as invalid and potential |
| HumanEval_124__p5 | kept | `date` → `date` | st verify if a submitted admission date is valid according to th |
| HumanEval_124__p5 | kept | `date` → `date` | cheduling protocols: The admission date must be provided in the  |
| HumanEval_124__p5 | kept | `date` → `date` | hould return True if the admission date meets all formatting and |
| HumanEval_127__orig | kept | `intersection` → `intersection` | to determine whether the length of intersection of these two ⏎    interv |
| HumanEval_127__orig | kept | `intersection` → `intersection` | s a prime number.⏎    Example, the intersection of the intervals (1, 3), |
| HumanEval_127__orig | kept | `intersection` → `intersection` | e number.⏎    If the length of the intersection is a prime number, retur |
| HumanEval_129__orig | kept | `grid` → `grid` | """⏎    Given a grid with N rows and N column |
| HumanEval_129__orig | kept | `grid` → `grid` | e integer k, ⏎    each cell of the grid contains a value. Every  |
| HumanEval_129__orig | kept | `grid` → `grid` | s exactly once on the cells of the grid.⏎⏎    You have to find t |
| HumanEval_129__orig | kept | `grid` → `grid` | he minimum path of length k in the grid. You can start⏎    from  |
| HumanEval_129__orig | kept | `grid` → `grid` | stinct).⏎    You CANNOT go off the grid.⏎    A path A (of length |
| HumanEval_129__p2 | kept | `grid` → `grid` | connected concepts (moving off the grid), and the path may revis |
| HumanEval_129__p5 | kept | `grid` → `grid` | o optimize driver routes through a grid of N x N zones (where N  |
| HumanEval_131__orig | kept | `digits` → `digits` | r n, return the product of the odd digits.⏎    Return 0 if all dig |
| HumanEval_131__orig | kept | `digits` → `digits` | he odd digits.⏎    Return 0 if all digits are even.⏎    For exampl |
| HumanEval_131__p1 | kept | `digits` → `digits` | ions by finding the product of odd digits in the score. Active int |
| HumanEval_131__p1 | kept | `digits` → `digits` | nteractions are represented by odd digits in the score, while pass |
| HumanEval_131__p1 | kept | `digits` → `digits` | teractions are represented by even digits. Return 0 if the user on |
| HumanEval_131__p2 | kept | `digits` → `digits` | , calculate the product of all odd digits within the number to gen |
| HumanEval_131__p2 | kept | `digits` → `digits` |  security validation score. If all digits in the transaction ID ar |
| HumanEval_131__p3 | kept | `digits` → `digits` | core by finding the product of all digits representing active ingr |
| HumanEval_131__p3 | kept | `digits` → `digits` | presenting active ingredients (odd digits) in the identifier. Acti |
| HumanEval_131__p3 | kept | `digits` → `digits` | ingredients are represented by odd digits, while inactive ingredie |
| HumanEval_131__p3 | kept | `digits` → `digits` | ngredients are represented by even digits. Return 0 if the medicat |
| HumanEval_131__p3 | kept | `digits` → `digits` | ns only inactive ingredients (even digits), as no drug interaction |
| HumanEval_131__p4 | kept | `digits` → `digits` | and returns the product of all odd digits within that number. If t |
| HumanEval_131__p4 | kept | `digits` → `digits` | student's response contains no odd digits, return 0 to indicate a  |
| HumanEval_131__p4 | kept | `digits` → `digits` | to indicate a pattern of even-only digits. This analysis will help |
| HumanEval_131__p4 | kept | `digits` → `digits` | sfully recognize and work with odd digits in multi-digit numbers.⏎ |
| HumanEval_131__p5 | kept | `digits` → `digits` |  by finding the product of all odd digits in its identifier, where |
| HumanEval_131__p5 | kept | `digits` → `digits` | igits in its identifier, where odd digits represent high-priority  |
| HumanEval_131__p5 | kept | `digits` → `digits` | oute identifier contains only even digits, return 0 to indicate it |
| HumanEval_140__p2 | kept | `text` → `text` | """⏎    Given a user's profile text, convert all single spac |
| HumanEval_140__p5 | kept | `text` → `text` | Given a student's essay submission text, standardize all single  |
| HumanEval_143__orig | kept | `sentence` → `sentence` |  are given a string representing a sentence,⏎    the sentence contai |
| HumanEval_143__orig | kept | `sentence` → `sentence` | g representing a sentence,⏎    the sentence contains some words sepa |
| HumanEval_143__orig | kept | `sentence` → `sentence` | ntains the words from the original sentence,⏎    whose lengths are p |
| HumanEval_143__p4 | kept | `sentence` → `sentence` | inal sequence in the text. Given a sentence from a student's essay c |
| HumanEval_143__p4 | kept | `sentence` → `sentence` | y letters and spaces, create a new sentence containing only those wo |
| HumanEval_144__orig | kept | `simplify` → `simplify` |  to implement a function that will simplify the expression⏎    x * n |
| HumanEval_152__orig | kept | `guess` → `guess` | e length denoting how far off each guess was. If they have guesse |
| HumanEval_152__orig | kept | `guess` → `guess` | he absolute difference between the guess and the score.⏎    ⏎     |
| HumanEval_152__p5 | kept | `compare` → `compare` | f-assessment abilities, we need to compare their predicted scores w |
| HumanEval_153__orig | kept | `extensions` → `extensions` | f a class (a string) and a list of extensions.⏎    The extensions are  |
| HumanEval_153__orig | kept | `extensions` → `extensions` |  and a list of extensions.⏎    The extensions are to be used to load a |
| HumanEval_153__orig | kept | `extensions` → `extensions` | Name.⏎    If there are two or more extensions with the same strength,  |
| HumanEval_153__orig | kept | `extensions` → `extensions` | as the class and a list of the⏎    extensions: ['SErviNGSliCes', 'Chee |
| HumanEval_153__p3 | kept | `extensions` → `extensions` |  list of available learning module extensions. Each extension's educat |
| HumanEval_153__p3 | kept | `extensions` → `extensions` | ect.ExtensionModule. When multiple extensions share the highest intens |
| HumanEval_153__p3 | kept | `extensions` → `extensions` | is "Mathematics" and the available extensions are ['ALGebra', 'GEOMETR |
| HumanEval_153__p5 | kept | `extensions` → `extensions` | tion module and a list of security extensions, you need to determine w |
| HumanEval_153__p5 | kept | `extensions` → `extensions` | TransactionAnalyzer' and available extensions like ['GeographicAnalysi |
| HumanEval_153__p5 | kept | `extensions` → `extensions` | ete security pipeline. If multiple extensions have equal strength, sel |
| HumanEval_156__p1 | kept | `number` → `number` | chievement level (represented as a number from 1 to 1000) into its |
| HumanEval_156__p4 | kept | `number` → `number` | tyle progress dashboard. The level number must be between 1 and 10 |
| HumanEval_160__orig | kept | `operator` → `operator` |     Operator list has at least one operator, and operand list has at |
| HumanEval_160__p1 | kept | `operator` → `operator` |  than the base_rates list, as each operator connects two consecutive |

## All mentions (1754)

| row | action | name | context |
|---|---|---|---|
| HumanEval_0__orig | kept | `numbers` → `numbers` | """ Check if in given list of numbers, are any two numbers clo |
| HumanEval_0__orig | kept | `numbers` → `numbers` | given list of numbers, are any two numbers closer to each other tha |
| HumanEval_0__orig | kept | `threshold` → `threshold` | loser to each other than⏎    given threshold.⏎    >>> has_close_eleme |
| HumanEval_0__orig | renamed | `has_close_elements` → `f` |  than⏎    given threshold.⏎    >>> has_close_elements([1.0, 2.0, 3.0], 0.5)⏎   |
| HumanEval_0__orig | renamed | `has_close_elements` → `f` |  2.0, 3.0], 0.5)⏎    False⏎    >>> has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0 |
| HumanEval_0__p1 | kept | `threshold` → `threshold` |  within a specified risk tolerance threshold of each other, indicatin |
| HumanEval_0__p1 | kept | `threshold` → `threshold` | ifference is less than the defined threshold value.⏎    ⏎    >>>has_c |
| HumanEval_0__p1 | renamed | `has_close_elements` → `f` | fined threshold value.⏎    ⏎    >>>has_close_elements([1.0, 2.0, 3.0], 0.5)⏎   |
| HumanEval_0__p1 | renamed | `has_close_elements` → `f` | , 2.0, 3.0], 0.5)⏎    False⏎    >>>has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0 |
| HumanEval_0__p2 | kept | `threshold` → `threshold` | less than the established clinical threshold, indicating they belong  |
| HumanEval_0__p2 | kept | `threshold` → `threshold` |  list of patient risk scores and a threshold value, identify if there |
| HumanEval_0__p2 | kept | `threshold` → `threshold` | ence is smaller than the specified threshold.⏎    ⏎    >>>has_close_e |
| HumanEval_0__p2 | renamed | `has_close_elements` → `f` | e specified threshold.⏎    ⏎    >>>has_close_elements([1.0, 2.0, 3.0], 0.5)⏎   |
| HumanEval_0__p2 | renamed | `has_close_elements` → `f` | , 2.0, 3.0], 0.5)⏎    False⏎    >>>has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0 |
| HumanEval_0__p3 | kept | `threshold` → `threshold` | s than the minimum safe separation threshold. The threshold represent |
| HumanEval_0__p3 | kept | `threshold` → `threshold` | mum safe separation threshold. The threshold represents the minimum r |
| HumanEval_0__p3 | renamed | `has_close_elements` → `f` | es this safety margin.⏎    ⏎    >>>has_close_elements([1.0, 2.0, 3.0], 0.5)⏎   |
| HumanEval_0__p3 | renamed | `has_close_elements` → `f` | , 2.0, 3.0], 0.5)⏎    False⏎    >>>has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0 |
| HumanEval_0__p4 | kept | `threshold` → `threshold` | less than the established clinical threshold, which could indicate th |
| HumanEval_0__p4 | kept | `threshold` → `threshold` |  list of patient risk scores and a threshold value representing the m |
| HumanEval_0__p4 | kept | `threshold` → `threshold` | are closer to each other than this threshold.⏎    ⏎    >>>has_close_e |
| HumanEval_0__p4 | renamed | `has_close_elements` → `f` | r than this threshold.⏎    ⏎    >>>has_close_elements([1.0, 2.0, 3.0], 0.5)⏎   |
| HumanEval_0__p4 | renamed | `has_close_elements` → `f` | , 2.0, 3.0], 0.5)⏎    False⏎    >>>has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0 |
| HumanEval_0__p5 | kept | `threshold` → `threshold` | milar than a predefined suspicious threshold, which could indicate po |
| HumanEval_0__p5 | kept | `threshold` → `threshold` | itting or fraudulent behavior. The threshold represents the minimum d |
| HumanEval_0__p5 | renamed | `has_close_elements` → `f` | ould trigger an alert.⏎    ⏎    >>>has_close_elements([1.0, 2.0, 3.0], 0.5)⏎   |
| HumanEval_0__p5 | renamed | `has_close_elements` → `f` | , 2.0, 3.0], 0.5)⏎    False⏎    >>>has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0 |
| HumanEval_1__orig | renamed | `separate_paren_groups` → `f` | paces in the input string.⏎    >>> separate_paren_groups('( ) (( )) (( )( ))')⏎   |
| HumanEval_1__p1 | renamed | `separate_paren_groups` → `f` | paces between modules.⏎    ⏎    >>>separate_paren_groups('( ) (( )) (( )( ))')⏎   |
| HumanEval_1__p2 | renamed | `separate_paren_groups` → `f` | dividual zone strings.⏎    ⏎    >>>separate_paren_groups('( ) (( )) (( )( ))')⏎   |
| HumanEval_1__p3 | renamed | `separate_paren_groups` → `f` | r individual analysis.⏎    ⏎    >>>separate_paren_groups('( ) (( )) (( )( ))')⏎   |
| HumanEval_1__p4 | renamed | `separate_paren_groups` → `f` | ed learning sequences.⏎    ⏎    >>>separate_paren_groups('( ) (( )) (( )( ))')⏎   |
| HumanEval_1__p5 | renamed | `separate_paren_groups` → `f` | ved with other groups.⏎    ⏎    >>>separate_paren_groups('( ) (( )) (( )( ))')⏎   |
| HumanEval_2__orig | kept | `number` → `number` | "" Given a positive floating point number, it can be decomposed in |
| HumanEval_2__orig | kept | `number` → `number` | largest integer smaller than given number) and decimals⏎    (lefto |
| HumanEval_2__orig | kept | `number` → `number` |     Return the decimal part of the number.⏎    >>> truncate_number |
| HumanEval_2__orig | renamed | `truncate_number` → `f` | ecimal part of the number.⏎    >>> truncate_number(3.5)⏎    0.5⏎    """ |
| HumanEval_2__p1 | renamed | `truncate_number` → `f` | partial vehicle count.⏎    ⏎    >>>truncate_number(3.5)⏎    0.5⏎    """ |
| HumanEval_2__p2 | renamed | `truncate_number` → `f` | oritization algorithm.⏎    ⏎    >>>truncate_number(3.5)⏎    0.5⏎    """ |
| HumanEval_2__p3 | kept | `number` → `number` |  student's test score as a decimal number, create a function that  |
| HumanEval_2__p3 | renamed | `truncate_number` → `f` | ning path adjustments.⏎    ⏎    >>>truncate_number(3.5)⏎    0.5⏎    """ |
| HumanEval_2__p4 | renamed | `truncate_number` → `f` | e or a large transfer.⏎    ⏎    >>>truncate_number(3.5)⏎    0.5⏎    """ |
| HumanEval_2__p5 | renamed | `truncate_number` → `f` |  interaction patterns.⏎    ⏎    >>>truncate_number(3.5)⏎    0.5⏎    """ |
| HumanEval_3__orig | kept | `operations` → `operations` | n a list of deposit and withdrawal operations on a bank account that s |
| HumanEval_3__orig | renamed | `below_zero` → `f` | se it should return False.⏎    >>> below_zero([1, 2, 3])⏎    False⏎    |
| HumanEval_3__orig | renamed | `below_zero` → `f` | _zero([1, 2, 3])⏎    False⏎    >>> below_zero([1, 2, -4, 5])⏎    True⏎ |
| HumanEval_3__p1 | renamed | `below_zero` → `f` | s and risk of default.⏎    ⏎    >>>below_zero([1, 2, 3])⏎    False⏎    |
| HumanEval_3__p1 | renamed | `below_zero` → `f` | w_zero([1, 2, 3])⏎    False⏎    >>>below_zero([1, 2, -4, 5])⏎    True⏎ |
| HumanEval_3__p2 | renamed | `below_zero` → `f` | credit scoring system.⏎    ⏎    >>>below_zero([1, 2, 3])⏎    False⏎    |
| HumanEval_3__p2 | renamed | `below_zero` → `f` | w_zero([1, 2, 3])⏎    False⏎    >>>below_zero([1, 2, -4, 5])⏎    True⏎ |
| HumanEval_3__p3 | renamed | `below_zero` → `f` | ess for loan approval.⏎    ⏎    >>>below_zero([1, 2, 3])⏎    False⏎    |
| HumanEval_3__p3 | renamed | `below_zero` → `f` | w_zero([1, 2, 3])⏎    False⏎    >>>below_zero([1, 2, -4, 5])⏎    True⏎ |
| HumanEval_3__p4 | renamed | `below_zero` → `f` | ess for loan approval.⏎    ⏎    >>>below_zero([1, 2, 3])⏎    False⏎    |
| HumanEval_3__p4 | renamed | `below_zero` → `f` | w_zero([1, 2, 3])⏎    False⏎    >>>below_zero([1, 2, -4, 5])⏎    True⏎ |
| HumanEval_3__p5 | renamed | `below_zero` → `f` | tion level throughout.⏎    ⏎    >>>below_zero([1, 2, 3])⏎    False⏎    |
| HumanEval_3__p5 | renamed | `below_zero` → `f` | w_zero([1, 2, 3])⏎    False⏎    >>>below_zero([1, 2, -4, 5])⏎    True⏎ |
| HumanEval_4__orig | kept | `numbers` → `numbers` | """ For a given list of input numbers, calculate Mean Absolute |
| HumanEval_4__orig | renamed | `mean_absolute_deviation` → `f` | D = average | x - x_mean |⏎    >>> mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])⏎   |
| HumanEval_4__p1 | renamed | `mean_absolute_deviation` → `f` | ncerning fluctuations.⏎    ⏎    >>>mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])⏎   |
| HumanEval_4__p2 | renamed | `mean_absolute_deviation` → `f` |  suspicious purchases.⏎    ⏎    >>>mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])⏎   |
| HumanEval_4__p3 | renamed | `mean_absolute_deviation` → `f` | onsistency or decline.⏎    ⏎    >>>mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])⏎   |
| HumanEval_4__p4 | renamed | `mean_absolute_deviation` → `f` | nset of health issues.⏎    ⏎    >>>mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])⏎   |
| HumanEval_4__p5 | renamed | `mean_absolute_deviation` → `f` |  needed for the class.⏎    ⏎    >>>mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])⏎   |
| HumanEval_6__orig | renamed | `parse_nested_parens` → `f` | g while ((())) has three.⏎⏎    >>> parse_nested_parens('(()()) ((())) () ((())( |
| HumanEval_6__p1 | renamed | `parse_nested_parens` → `f` | mmediate intervention.⏎    ⏎    >>>parse_nested_parens('(()()) ((())) () ((())( |
| HumanEval_6__p2 | renamed | `parse_nested_parens` → `f` |  programming concepts.⏎    ⏎    >>>parse_nested_parens('(()()) ((())) () ((())( |
| HumanEval_6__p3 | renamed | `parse_nested_parens` → `f` | nts with a depth of 3.⏎    ⏎    >>>parse_nested_parens('(()()) ((())) () ((())( |
| HumanEval_6__p4 | renamed | `parse_nested_parens` → `f` |  dependencies present.⏎    ⏎    >>>parse_nested_parens('(()()) ((())) () ((())( |
| HumanEval_6__p5 | renamed | `parse_nested_parens` → `f` |  treatment approaches.⏎    ⏎    >>>parse_nested_parens('(()()) ((())) () ((())( |
| HumanEval_9__orig | renamed | `rolling_max` → `f` | oment⏎    in the sequence.⏎    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])⏎  |
| HumanEval_9__p1 | renamed | `rolling_max` → `f` |  and overflow routing.⏎    ⏎    >>>rolling_max([1, 2, 3, 2, 3, 4, 2])⏎  |
| HumanEval_9__p2 | renamed | `rolling_max` → `f` | nomalies in real-time.⏎    ⏎    >>>rolling_max([1, 2, 3, 2, 3, 4, 2])⏎  |
| HumanEval_9__p3 | renamed | `rolling_max` → `f` | he transaction stream.⏎    ⏎    >>>rolling_max([1, 2, 3, 2, 3, 4, 2])⏎  |
| HumanEval_9__p4 | renamed | `rolling_max` → `f` | mize staff scheduling.⏎    ⏎    >>>rolling_max([1, 2, 3, 2, 3, 4, 2])⏎  |
| HumanEval_9__p5 | renamed | `rolling_max` → `f` |  require intervention.⏎    ⏎    >>>rolling_max([1, 2, 3, 2, 3, 4, 2])⏎  |
| HumanEval_10__orig | kept | `string` → `string` | ndrome that begins with a supplied string.⏎    Algorithm idea is s |
| HumanEval_10__orig | kept | `string` → `string` | nd the longest postfix of supplied string that is a palindrome.⏎   |
| HumanEval_10__orig | kept | `string` → `string` | me.⏎    - Append to the end of the string reverse of a string pref |
| HumanEval_10__orig | kept | `string` → `string` | the end of the string reverse of a string prefix that comes before |
| HumanEval_10__orig | renamed | `make_palindrome` → `f` | re the palindromic suffix.⏎    >>> make_palindrome('')⏎    ''⏎    >>> make_ |
| HumanEval_10__orig | renamed | `make_palindrome` → `f` | make_palindrome('')⏎    ''⏎    >>> make_palindrome('cat')⏎    'catac'⏎    > |
| HumanEval_10__orig | renamed | `make_palindrome` → `f` | indrome('cat')⏎    'catac'⏎    >>> make_palindrome('cata')⏎    'catac'⏎     |
| HumanEval_10__p1 | renamed | `make_palindrome` → `f` | tric pattern matching.⏎    ⏎    >>>make_palindrome('')⏎    ''⏎    >>>make_p |
| HumanEval_10__p1 | renamed | `make_palindrome` → `f` | >make_palindrome('')⏎    ''⏎    >>>make_palindrome('cat')⏎    'catac'⏎    > |
| HumanEval_10__p1 | renamed | `make_palindrome` → `f` | lindrome('cat')⏎    'catac'⏎    >>>make_palindrome('cata')⏎    'catac'⏎     |
| HumanEval_10__p2 | renamed | `make_palindrome` → `f` | rn recognition skills.⏎    ⏎    >>>make_palindrome('')⏎    ''⏎    >>>make_p |
| HumanEval_10__p2 | renamed | `make_palindrome` → `f` | >make_palindrome('')⏎    ''⏎    >>>make_palindrome('cat')⏎    'catac'⏎    > |
| HumanEval_10__p2 | renamed | `make_palindrome` → `f` | lindrome('cat')⏎    'catac'⏎    >>>make_palindrome('cata')⏎    'catac'⏎     |
| HumanEval_10__p3 | renamed | `make_palindrome` → `f` |  symmetrical sequence.⏎    ⏎    >>>make_palindrome('')⏎    ''⏎    >>>make_p |
| HumanEval_10__p3 | renamed | `make_palindrome` → `f` | >make_palindrome('')⏎    ''⏎    >>>make_palindrome('cat')⏎    'catac'⏎    > |
| HumanEval_10__p3 | renamed | `make_palindrome` → `f` | lindrome('cat')⏎    'catac'⏎    >>>make_palindrome('cata')⏎    'catac'⏎     |
| HumanEval_10__p4 | renamed | `make_palindrome` → `f` | biochemical behaviors.⏎    ⏎    >>>make_palindrome('')⏎    ''⏎    >>>make_p |
| HumanEval_10__p4 | renamed | `make_palindrome` → `f` | >make_palindrome('')⏎    ''⏎    >>>make_palindrome('cat')⏎    'catac'⏎    > |
| HumanEval_10__p4 | renamed | `make_palindrome` → `f` | lindrome('cat')⏎    'catac'⏎    >>>make_palindrome('cata')⏎    'catac'⏎     |
| HumanEval_10__p5 | renamed | `make_palindrome` → `f` | from either direction.⏎    ⏎    >>>make_palindrome('')⏎    ''⏎    >>>make_p |
| HumanEval_10__p5 | renamed | `make_palindrome` → `f` | >make_palindrome('')⏎    ''⏎    >>>make_palindrome('cat')⏎    'catac'⏎    > |
| HumanEval_10__p5 | renamed | `make_palindrome` → `f` | lindrome('cat')⏎    'catac'⏎    >>>make_palindrome('cata')⏎    'catac'⏎     |
| HumanEval_11__orig | renamed | `string_xor` → `f` | n result also as a string.⏎    >>> string_xor('010', '110')⏎    '100'⏎ |
| HumanEval_11__p1 | renamed | `string_xor` → `f` | dical staff attention.⏎    ⏎    >>>string_xor('010', '110')⏎    '100'⏎ |
| HumanEval_11__p2 | renamed | `string_xor` → `f` | ate correct responses.⏎    ⏎    >>>string_xor('010', '110')⏎    '100'⏎ |
| HumanEval_11__p3 | renamed | `string_xor` → `f` |  and 0s where they do.⏎    ⏎    >>>string_xor('010', '110')⏎    '100'⏎ |
| HumanEval_11__p4 | renamed | `string_xor` → `f` | should be marked as 0.⏎    ⏎    >>>string_xor('010', '110')⏎    '100'⏎ |
| HumanEval_11__p5 | renamed | `string_xor` → `f` | nts with both issues).⏎    ⏎    >>>string_xor('010', '110')⏎    '100'⏎ |
| HumanEval_12__orig | kept | `strings` → `strings` | """ Out of list of strings, return the longest one. |
| HumanEval_12__orig | kept | `strings` → `strings` |  first one in case of multiple⏎    strings of the same length. Retu |
| HumanEval_12__orig | kept | `longest` → `longest` | Out of list of strings, return the longest one. Return the first on |
| HumanEval_12__orig | renamed | `longest` → `f` | e the input list is empty.⏎    >>> longest([])⏎⏎    >>> longest(['a |
| HumanEval_12__orig | renamed | `longest` → `f` | mpty.⏎    >>> longest([])⏎⏎    >>> longest(['a', 'b', 'c'])⏎    'a' |
| HumanEval_12__orig | renamed | `longest` → `f` | t(['a', 'b', 'c'])⏎    'a'⏎    >>> longest(['a', 'bb', 'ccc'])⏎     |
| HumanEval_12__p1 | kept | `longest` → `longest` | n system, you need to identify the longest user post from a queue o |
| HumanEval_12__p1 | kept | `longest` → `longest` | of text posts, find and return the longest post, as longer content  |
| HumanEval_12__p1 | renamed | `longest` → `f` |  posts require review.⏎    ⏎    >>>longest(['a', 'b', 'c'])⏎    'a' |
| HumanEval_12__p1 | renamed | `longest` → `f` | st(['a', 'b', 'c'])⏎    'a'⏎    >>>longest(['a', 'bb', 'ccc'])⏎     |
| HumanEval_12__p2 | renamed | `longest` → `f` | x suspicious patterns.⏎    ⏎    >>>longest(['a', 'b', 'c'])⏎    'a' |
| HumanEval_12__p2 | renamed | `longest` → `f` | st(['a', 'b', 'c'])⏎    'a'⏎    >>>longest(['a', 'bb', 'ccc'])⏎     |
| HumanEval_12__p3 | kept | `longest` → `longest` | y finding the description with the longest character count. If mult |
| HumanEval_12__p3 | renamed | `longest` → `f` | table offerings exist.⏎    ⏎    >>>longest(['a', 'b', 'c'])⏎    'a' |
| HumanEval_12__p3 | renamed | `longest` → `f` | st(['a', 'b', 'c'])⏎    'a'⏎    >>>longest(['a', 'bb', 'ccc'])⏎     |
| HumanEval_12__p4 | kept | `longest` → `longest` | hould select the resource with the longest title, as it typically i |
| HumanEval_12__p4 | renamed | `longest` → `f` | dations are available.⏎    ⏎    >>>longest(['a', 'b', 'c'])⏎    'a' |
| HumanEval_12__p4 | renamed | `longest` → `f` | st(['a', 'b', 'c'])⏎    'a'⏎    >>>longest(['a', 'bb', 'ccc'])⏎     |
| HumanEval_12__p5 | renamed | `longest` → `f` |  empty content stream.⏎    ⏎    >>>longest(['a', 'b', 'c'])⏎    'a' |
| HumanEval_12__p5 | renamed | `longest` → `f` | st(['a', 'b', 'c'])⏎    'a'⏎    >>>longest(['a', 'bb', 'ccc'])⏎     |
| HumanEval_13__orig | renamed | `greatest_common_divisor` → `f` | or of two integers a and b⏎    >>> greatest_common_divisor(3, 5)⏎    1⏎    >>> grea |
| HumanEval_13__orig | renamed | `greatest_common_divisor` → `f` | common_divisor(3, 5)⏎    1⏎    >>> greatest_common_divisor(25, 15)⏎    5⏎    """ |
| HumanEval_13__p1 | renamed | `greatest_common_divisor` → `f` | me number of students.⏎    ⏎    >>>greatest_common_divisor(3, 5)⏎    1⏎    >>>great |
| HumanEval_13__p1 | renamed | `greatest_common_divisor` → `f` | _common_divisor(3, 5)⏎    1⏎    >>>greatest_common_divisor(25, 15)⏎    5⏎    """ |
| HumanEval_13__p2 | renamed | `greatest_common_divisor` → `f` | for credit assessment.⏎    ⏎    >>>greatest_common_divisor(3, 5)⏎    1⏎    >>>great |
| HumanEval_13__p2 | renamed | `greatest_common_divisor` → `f` | _common_divisor(3, 5)⏎    1⏎    >>>greatest_common_divisor(25, 15)⏎    5⏎    """ |
| HumanEval_13__p3 | renamed | `greatest_common_divisor` → `f` | ced learning segments.⏎    ⏎    >>>greatest_common_divisor(3, 5)⏎    1⏎    >>>great |
| HumanEval_13__p3 | renamed | `greatest_common_divisor` → `f` | _common_divisor(3, 5)⏎    1⏎    >>>greatest_common_divisor(25, 15)⏎    5⏎    """ |
| HumanEval_13__p4 | renamed | `greatest_common_divisor` → `f` | both career interests.⏎    ⏎    >>>greatest_common_divisor(3, 5)⏎    1⏎    >>>great |
| HumanEval_13__p4 | renamed | `greatest_common_divisor` → `f` | _common_divisor(3, 5)⏎    1⏎    >>>greatest_common_divisor(25, 15)⏎    5⏎    """ |
| HumanEval_13__p5 | renamed | `greatest_common_divisor` → `f` |  readmission interval.⏎    ⏎    >>>greatest_common_divisor(3, 5)⏎    1⏎    >>>great |
| HumanEval_13__p5 | renamed | `greatest_common_divisor` → `f` | _common_divisor(3, 5)⏎    1⏎    >>>greatest_common_divisor(25, 15)⏎    5⏎    """ |
| HumanEval_15__orig | renamed | `n` → `a` | mited numbers starting from 0 upto n inclusive.⏎    >>> strin |
| HumanEval_15__orig | renamed | `string_sequence` → `f` | g from 0 upto n inclusive.⏎    >>> string_sequence(0)⏎    '0'⏎    >>> strin |
| HumanEval_15__orig | renamed | `string_sequence` → `f` | string_sequence(0)⏎    '0'⏎    >>> string_sequence(5)⏎    '0 1 2 3 4 5'⏎    |
| HumanEval_15__p1 | renamed | `n` → `a` | il reaching the final destination (n), with each identifier s |
| HumanEval_15__p1 | renamed | `string_sequence` → `f` | optimization purposes.⏎    ⏎    >>>string_sequence(0)⏎    '0'⏎    >>>string |
| HumanEval_15__p1 | renamed | `string_sequence` → `f` | >string_sequence(0)⏎    '0'⏎    >>>string_sequence(5)⏎    '0 1 2 3 4 5'⏎    |
| HumanEval_15__p2 | renamed | `n` → `a` | acking IDs starting from 0 through n inclusive, which will be |
| HumanEval_15__p2 | renamed | `string_sequence` → `f` | he student population.⏎    ⏎    >>>string_sequence(0)⏎    '0'⏎    >>>string |
| HumanEval_15__p2 | renamed | `string_sequence` → `f` | >string_sequence(0)⏎    '0'⏎    >>>string_sequence(5)⏎    '0 1 2 3 4 5'⏎    |
| HumanEval_15__p3 | renamed | `n` → `a` |  to the most recent transaction ID n. The generated sequence  |
| HumanEval_15__p3 | renamed | `string_sequence` → `f` | suspicious activities.⏎    ⏎    >>>string_sequence(0)⏎    '0'⏎    >>>string |
| HumanEval_15__p3 | renamed | `string_sequence` → `f` | >string_sequence(0)⏎    '0'⏎    >>>string_sequence(5)⏎    '0 1 2 3 4 5'⏎    |
| HumanEval_15__p4 | renamed | `n` → `a` | hrough the final evaluation point (n), where each checkpoint  |
| HumanEval_15__p4 | renamed | `string_sequence` → `f` | s separated by spaces.⏎    ⏎    >>>string_sequence(0)⏎    '0'⏎    >>>string |
| HumanEval_15__p4 | renamed | `string_sequence` → `f` | >string_sequence(0)⏎    '0'⏎    >>>string_sequence(5)⏎    '0 1 2 3 4 5'⏎    |
| HumanEval_15__p5 | renamed | `n` → `a` |  to their final achievement level (n). The sequence should sh |
| HumanEval_15__p5 | renamed | `string_sequence` → `f` |  separated by a space.⏎    ⏎    >>>string_sequence(0)⏎    '0'⏎    >>>string |
| HumanEval_15__p5 | renamed | `string_sequence` → `f` | >string_sequence(0)⏎    '0'⏎    >>>string_sequence(5)⏎    '0 1 2 3 4 5'⏎    |
| HumanEval_16__orig | kept | `string` → `string` | """ Given a string, find out how many disti |
| HumanEval_16__orig | renamed | `count_distinct_characters` → `f` | f case) does it consist of⏎    >>> count_distinct_characters('xyzXYZ')⏎    3⏎    >>>  |
| HumanEval_16__orig | renamed | `count_distinct_characters` → `f` | characters('xyzXYZ')⏎    3⏎    >>> count_distinct_characters('Jerry')⏎    4⏎    """ |
| HumanEval_16__p1 | renamed | `count_distinct_characters` → `f` | mful content patterns.⏎    ⏎    >>>count_distinct_characters('xyzXYZ')⏎    3⏎    >>>c |
| HumanEval_16__p1 | renamed | `count_distinct_characters` → `f` | _characters('xyzXYZ')⏎    3⏎    >>>count_distinct_characters('Jerry')⏎    4⏎    """ |
| HumanEval_16__p2 | renamed | `count_distinct_characters` → `f` | aracter variety usage.⏎    ⏎    >>>count_distinct_characters('xyzXYZ')⏎    3⏎    >>>c |
| HumanEval_16__p2 | renamed | `count_distinct_characters` → `f` | _characters('xyzXYZ')⏎    3⏎    >>>count_distinct_characters('Jerry')⏎    4⏎    """ |
| HumanEval_16__p3 | renamed | `count_distinct_characters` → `f` | rdless of letter case.⏎    ⏎    >>>count_distinct_characters('xyzXYZ')⏎    3⏎    >>>c |
| HumanEval_16__p3 | renamed | `count_distinct_characters` → `f` | _characters('xyzXYZ')⏎    3⏎    >>>count_distinct_characters('Jerry')⏎    4⏎    """ |
| HumanEval_16__p4 | renamed | `count_distinct_characters` → `f` | eet management system.⏎    ⏎    >>>count_distinct_characters('xyzXYZ')⏎    3⏎    >>>c |
| HumanEval_16__p4 | renamed | `count_distinct_characters` → `f` | _characters('xyzXYZ')⏎    3⏎    >>>count_distinct_characters('Jerry')⏎    4⏎    """ |
| HumanEval_16__p5 | renamed | `count_distinct_characters` → `f` | ute naming convention.⏎    ⏎    >>>count_distinct_characters('xyzXYZ')⏎    3⏎    >>>c |
| HumanEval_16__p5 | renamed | `count_distinct_characters` → `f` | _characters('xyzXYZ')⏎    3⏎    >>>count_distinct_characters('Jerry')⏎    4⏎    """ |
| HumanEval_17__orig | renamed | `parse_music` → `f` | ater note, lasts one beat⏎⏎    >>> parse_music('o o| .| o| o| .| .| .|  |
| HumanEval_17__p1 | renamed | `parse_music` → `f` | ponding note in beats.⏎    ⏎    >>>parse_music('o o| .| o| o| .| .| .|  |
| HumanEval_17__p2 | renamed | `parse_music` → `f` | ler note combinations.⏎    ⏎    >>>parse_music('o o| .| o| o| .| .| .|  |
| HumanEval_17__p3 | renamed | `parse_music` → `f` | heir rhythm exercises.⏎    ⏎    >>>parse_music('o o| .| o| o| .| .| .|  |
| HumanEval_17__p4 | renamed | `parse_music` → `f` | basic rhythm concepts.⏎    ⏎    >>>parse_music('o o| .| o| o| .| .| .|  |
| HumanEval_17__p5 | renamed | `parse_music` → `f` | ifficulty accordingly.⏎    ⏎    >>>parse_music('o o| .| o| o| .| .| .|  |
| HumanEval_18__orig | kept | `string` → `string` | tring can be found in the original string. Count overlaping cases. |
| HumanEval_18__orig | kept | `substring` → `substring` | """ Find how many times a given substring can be found in the orig |
| HumanEval_18__orig | renamed | `how_many_times` → `f` | g. Count overlaping cases.⏎    >>> how_many_times('', 'a')⏎    0⏎    >>> h |
| HumanEval_18__orig | renamed | `how_many_times` → `f` | _many_times('', 'a')⏎    0⏎    >>> how_many_times('aaa', 'a')⏎    3⏎    >> |
| HumanEval_18__orig | renamed | `how_many_times` → `f` | ny_times('aaa', 'a')⏎    3⏎    >>> how_many_times('aaaa', 'aa')⏎    3⏎     |
| HumanEval_18__p1 | renamed | `how_many_times` → `f` | ing abnormal patterns.⏎    ⏎    >>>how_many_times('', 'a')⏎    0⏎    >>>ho |
| HumanEval_18__p1 | renamed | `how_many_times` → `f` | w_many_times('', 'a')⏎    0⏎    >>>how_many_times('aaa', 'a')⏎    3⏎    >> |
| HumanEval_18__p1 | renamed | `how_many_times` → `f` | any_times('aaa', 'a')⏎    3⏎    >>>how_many_times('aaaa', 'aa')⏎    3⏎     |
| HumanEval_18__p2 | renamed | `how_many_times` → `f` | haracters in the post.⏎    ⏎    >>>how_many_times('', 'a')⏎    0⏎    >>>ho |
| HumanEval_18__p2 | renamed | `how_many_times` → `f` | w_many_times('', 'a')⏎    0⏎    >>>how_many_times('aaa', 'a')⏎    3⏎    >> |
| HumanEval_18__p2 | renamed | `how_many_times` → `f` | any_times('aaa', 'a')⏎    3⏎    >>>how_many_times('aaaa', 'aa')⏎    3⏎     |
| HumanEval_18__p3 | renamed | `how_many_times` → `f` | ed additional support.⏎    ⏎    >>>how_many_times('', 'a')⏎    0⏎    >>>ho |
| HumanEval_18__p3 | renamed | `how_many_times` → `f` | w_many_times('', 'a')⏎    0⏎    >>>how_many_times('aaa', 'a')⏎    3⏎    >> |
| HumanEval_18__p3 | renamed | `how_many_times` → `f` | any_times('aaa', 'a')⏎    3⏎    >>>how_many_times('aaaa', 'aa')⏎    3⏎     |
| HumanEval_18__p4 | renamed | `how_many_times` → `f` | nt behavior templates.⏎    ⏎    >>>how_many_times('', 'a')⏎    0⏎    >>>ho |
| HumanEval_18__p4 | renamed | `how_many_times` → `f` | w_many_times('', 'a')⏎    0⏎    >>>how_many_times('aaa', 'a')⏎    3⏎    >> |
| HumanEval_18__p4 | renamed | `how_many_times` → `f` | any_times('aaa', 'a')⏎    3⏎    >>>how_many_times('aaaa', 'aa')⏎    3⏎     |
| HumanEval_18__p5 | renamed | `how_many_times` → `f` | indicators are missed.⏎    ⏎    >>>how_many_times('', 'a')⏎    0⏎    >>>ho |
| HumanEval_18__p5 | renamed | `how_many_times` → `f` | w_many_times('', 'a')⏎    0⏎    >>>how_many_times('aaa', 'a')⏎    3⏎    >> |
| HumanEval_18__p5 | renamed | `how_many_times` → `f` | any_times('aaa', 'a')⏎    3⏎    >>>how_many_times('aaaa', 'aa')⏎    3⏎     |
| HumanEval_19__orig | kept | `numbers` → `numbers` | 'nine'.⏎    Return the string with numbers sorted from smallest to  |
| HumanEval_19__orig | renamed | `sort_numbers` → `f` | d from smallest to largest⏎    >>> sort_numbers('three one five')⏎    'o |
| HumanEval_19__p1 | renamed | `sort_numbers` → `f` | ble to most expensive.⏎    ⏎    >>>sort_numbers('three one five')⏎    'o |
| HumanEval_19__p2 | renamed | `sort_numbers` → `f` | em in ascending order.⏎    ⏎    >>>sort_numbers('three one five')⏎    'o |
| HumanEval_19__p3 | renamed | `sort_numbers` → `f` | sessment calculations.⏎    ⏎    >>>sort_numbers('three one five')⏎    'o |
| HumanEval_19__p4 | renamed | `sort_numbers` → `f` | lest to largest value.⏎    ⏎    >>>sort_numbers('three one five')⏎    'o |
| HumanEval_19__p5 | kept | `numbers` → `numbers` | patient arrivals using written-out numbers from 'zero' to 'nine' (e |
| HumanEval_19__p5 | kept | `numbers` → `numbers` |  space-separated string of written numbers representing hourly pati |
| HumanEval_19__p5 | kept | `numbers` → `numbers` | ient arrivals and returns the same numbers sorted in ascending orde |
| HumanEval_19__p5 | renamed | `sort_numbers` → `f` | ed in ascending order.⏎    ⏎    >>>sort_numbers('three one five')⏎    'o |
| HumanEval_20__orig | kept | `numbers` → `numbers` | """ From a supplied list of numbers (of length at least two) |
| HumanEval_20__orig | renamed | `find_closest_elements` → `f` | er number, larger number).⏎    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__orig | renamed | `find_closest_elements` → `f` |  5.0, 2.2])⏎    (2.0, 2.2)⏎    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p1 | renamed | `find_closest_elements` → `f` |  recommendation match.⏎    ⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p1 | renamed | `find_closest_elements` → `f` | , 5.0, 2.2])⏎    (2.0, 2.2)⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p2 | renamed | `find_closest_elements` → `f` | mission probabilities.⏎    ⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p2 | renamed | `find_closest_elements` → `f` | , 5.0, 2.2])⏎    (2.0, 2.2)⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p3 | renamed | `find_closest_elements` → `f` | fference between them.⏎    ⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p3 | renamed | `find_closest_elements` → `f` | , 5.0, 2.2])⏎    (2.0, 2.2)⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p4 | renamed | `find_closest_elements` → `f` | tervention strategies.⏎    ⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p4 | renamed | `find_closest_elements` → `f` | , 5.0, 2.2])⏎    (2.0, 2.2)⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p5 | renamed | `find_closest_elements` → `f` | e learning activities.⏎    ⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_20__p5 | renamed | `find_closest_elements` → `f` | , 5.0, 2.2])⏎    (2.0, 2.2)⏎    >>>find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_21__orig | kept | `numbers` → `numbers` | """ Given list of numbers (of at least two element |
| HumanEval_21__orig | renamed | `rescale_to_unit` → `f` |  the largest will become 1⏎    >>> rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_21__p1 | renamed | `rescale_to_unit` → `f` | ps between all scores.⏎    ⏎    >>>rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_21__p2 | renamed | `rescale_to_unit` → `f` | ifficulty adjustments.⏎    ⏎    >>>rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_21__p3 | renamed | `rescale_to_unit` → `f` | t hospital conditions.⏎    ⏎    >>>rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_21__p4 | renamed | `rescale_to_unit` → `f` | ips between all posts.⏎    ⏎    >>>rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_21__p5 | renamed | `rescale_to_unit` → `f` | vider scoring systems.⏎    ⏎    >>>rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0 |
| HumanEval_24__orig | renamed | `n` → `a` | """ For a given number n, find the largest number |
| HumanEval_24__orig | renamed | `n` → `a` | nd the largest number that divides n evenly, smaller than n⏎  |
| HumanEval_24__orig | renamed | `n` → `a` | hat divides n evenly, smaller than n⏎    >>> largest_divisor( |
| HumanEval_24__orig | renamed | `largest_divisor` → `f` | s n evenly, smaller than n⏎    >>> largest_divisor(15)⏎    5⏎    """ |
| HumanEval_24__p1 | renamed | `largest_divisor` → `f` |  the total class size.⏎    ⏎    >>>largest_divisor(15)⏎    5⏎    """ |
| HumanEval_24__p2 | renamed | `largest_divisor` → `f` | dentical transactions.⏎    ⏎    >>>largest_divisor(15)⏎    5⏎    """ |
| HumanEval_24__p3 | renamed | `largest_divisor` → `f` | tal interaction count.⏎    ⏎    >>>largest_divisor(15)⏎    5⏎    """ |
| HumanEval_24__p4 | renamed | `largest_divisor` → `f` | hat evenly divides it.⏎    ⏎    >>>largest_divisor(15)⏎    5⏎    """ |
| HumanEval_24__p5 | renamed | `largest_divisor` → `f` | r parallel processing.⏎    ⏎    >>>largest_divisor(15)⏎    5⏎    """ |
| HumanEval_25__orig | renamed | `factorize` → `f` | the product of all factors⏎    >>> factorize(8)⏎    [2, 2, 2]⏎    >>> |
| HumanEval_25__orig | renamed | `factorize` → `f` | factorize(8)⏎    [2, 2, 2]⏎    >>> factorize(25)⏎    [5, 5]⏎    >>> f |
| HumanEval_25__orig | renamed | `factorize` → `f` | > factorize(25)⏎    [5, 5]⏎    >>> factorize(70)⏎    [2, 5, 7]⏎    "" |
| HumanEval_25__p1 | renamed | `factorize` → `f` | grity of the analysis.⏎    ⏎    >>>factorize(8)⏎    [2, 2, 2]⏎    >>> |
| HumanEval_25__p1 | renamed | `factorize` → `f` | >factorize(8)⏎    [2, 2, 2]⏎    >>>factorize(25)⏎    [5, 5]⏎    >>>fa |
| HumanEval_25__p1 | renamed | `factorize` → `f` | >>>factorize(25)⏎    [5, 5]⏎    >>>factorize(70)⏎    [2, 5, 7]⏎    "" |
| HumanEval_25__p2 | renamed | `factorize` → `f` | hensive risk coverage.⏎    ⏎    >>>factorize(8)⏎    [2, 2, 2]⏎    >>> |
| HumanEval_25__p2 | renamed | `factorize` → `f` | >factorize(8)⏎    [2, 2, 2]⏎    >>>factorize(25)⏎    [5, 5]⏎    >>>fa |
| HumanEval_25__p2 | renamed | `factorize` → `f` | >>>factorize(25)⏎    [5, 5]⏎    >>>factorize(70)⏎    [2, 5, 7]⏎    "" |
| HumanEval_25__p3 | renamed | `factorize` → `f` | in the fraud analysis.⏎    ⏎    >>>factorize(8)⏎    [2, 2, 2]⏎    >>> |
| HumanEval_25__p3 | renamed | `factorize` → `f` | >factorize(8)⏎    [2, 2, 2]⏎    >>>factorize(25)⏎    [5, 5]⏎    >>>fa |
| HumanEval_25__p3 | renamed | `factorize` → `f` | >>>factorize(25)⏎    [5, 5]⏎    >>>factorize(70)⏎    [2, 5, 7]⏎    "" |
| HumanEval_25__p4 | renamed | `n` → `a` |  number of suspicious transactions n by breaking it down into |
| HumanEval_25__p4 | renamed | `n` → `a` | al number of observed transactions n. List these prime interv |
| HumanEval_25__p4 | renamed | `factorize` → `f` | pattern decomposition.⏎    ⏎    >>>factorize(8)⏎    [2, 2, 2]⏎    >>> |
| HumanEval_25__p4 | renamed | `factorize` → `f` | >factorize(8)⏎    [2, 2, 2]⏎    >>>factorize(25)⏎    [5, 5]⏎    >>>fa |
| HumanEval_25__p4 | renamed | `factorize` → `f` | >>>factorize(25)⏎    [5, 5]⏎    >>>factorize(70)⏎    [2, 5, 7]⏎    "" |
| HumanEval_25__p5 | renamed | `factorize` → `f` | original network size.⏎    ⏎    >>>factorize(8)⏎    [2, 2, 2]⏎    >>> |
| HumanEval_25__p5 | renamed | `factorize` → `f` | >factorize(8)⏎    [2, 2, 2]⏎    >>>factorize(25)⏎    [5, 5]⏎    >>>fa |
| HumanEval_25__p5 | renamed | `factorize` → `f` | >>>factorize(25)⏎    [5, 5]⏎    >>>factorize(70)⏎    [2, 5, 7]⏎    "" |
| HumanEval_26__orig | renamed | `remove_duplicates` → `f` |  the same as in the input.⏎    >>> remove_duplicates([1, 2, 3, 2, 4])⏎    [1, |
| HumanEval_26__p1 | renamed | `remove_duplicates` → `f` | sion analysis program.⏎    ⏎    >>>remove_duplicates([1, 2, 3, 2, 4])⏎    [1, |
| HumanEval_26__p2 | kept | `numbers` → `numbers` |  counts, remove all patient volume numbers that have occurred multi |
| HumanEval_26__p2 | renamed | `remove_duplicates` → `f` | ese exceptional cases.⏎    ⏎    >>>remove_duplicates([1, 2, 3, 2, 4])⏎    [1, |
| HumanEval_26__p3 | renamed | `remove_duplicates` → `f` | is reviewed only once.⏎    ⏎    >>>remove_duplicates([1, 2, 3, 2, 4])⏎    [1, |
| HumanEval_26__p4 | renamed | `remove_duplicates` → `f` |  learning progression.⏎    ⏎    >>>remove_duplicates([1, 2, 3, 2, 4])⏎    [1, |
| HumanEval_26__p5 | renamed | `remove_duplicates` → `f` |  safe medication list.⏎    ⏎    >>>remove_duplicates([1, 2, 3, 2, 4])⏎    [1, |
| HumanEval_27__orig | kept | `string` → `string` | """ For a given string, flip lowercase characte |
| HumanEval_27__orig | renamed | `flip_case` → `f` | nd uppercase to lowercase.⏎    >>> flip_case('Hello')⏎    'hELLO'⏎    |
| HumanEval_27__p1 | kept | `string` → `string` | e of each character in the message string, where uppercase letters |
| HumanEval_27__p1 | renamed | `flip_case` → `f` | alphabetic characters.⏎    ⏎    >>>flip_case('Hello')⏎    'hELLO'⏎    |
| HumanEval_27__p2 | renamed | `flip_case` → `f` | nal message structure.⏎    ⏎    >>>flip_case('Hello')⏎    'hELLO'⏎    |
| HumanEval_27__p3 | kept | `string` → `string` | ppercase. Given a status indicator string, write a function that i |
| HumanEval_27__p3 | renamed | `flip_case` → `f` | al character sequence.⏎    ⏎    >>>flip_case('Hello')⏎    'hELLO'⏎    |
| HumanEval_27__p4 | renamed | `flip_case` → `f` | s across the platform.⏎    ⏎    >>>flip_case('Hello')⏎    'hELLO'⏎    |
| HumanEval_27__p5 | kept | `string` → `string` |  takes a patient record identifier string and converts all lowerca |
| HumanEval_27__p5 | renamed | `flip_case` → `f` | n their original form.⏎    ⏎    >>>flip_case('Hello')⏎    'hELLO'⏎    |
| HumanEval_29__orig | kept | `strings` → `strings` | """ Filter an input list of strings only for ones that start |
| HumanEval_29__orig | kept | `prefix` → `prefix` | y for ones that start with a given prefix.⏎    >>> filter_by_prefi |
| HumanEval_29__orig | renamed | `filter_by_prefix` → `f` | start with a given prefix.⏎    >>> filter_by_prefix([], 'a')⏎    []⏎    >>>  |
| HumanEval_29__orig | renamed | `filter_by_prefix` → `f` | _by_prefix([], 'a')⏎    []⏎    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'a |
| HumanEval_29__p1 | kept | `prefix` → `prefix` | es start with the designated track prefix. For example, filtering  |
| HumanEval_29__p1 | kept | `prefix` → `prefix` | or example, filtering modules with prefix "MATH" would return all  |
| HumanEval_29__p1 | renamed | `filter_by_prefix` → `f` | puter science courses.⏎    ⏎    >>>filter_by_prefix([], 'a')⏎    []⏎    >>>f |
| HumanEval_29__p1 | renamed | `filter_by_prefix` → `f` | r_by_prefix([], 'a')⏎    []⏎    >>>filter_by_prefix(['abc', 'bcd', 'cde', 'a |
| HumanEval_29__p2 | renamed | `filter_by_prefix` → `f` | ters of each username.⏎    ⏎    >>>filter_by_prefix([], 'a')⏎    []⏎    >>>f |
| HumanEval_29__p2 | renamed | `filter_by_prefix` → `f` | r_by_prefix([], 'a')⏎    []⏎    >>>filter_by_prefix(['abc', 'bcd', 'cde', 'a |
| HumanEval_29__p3 | kept | `prefix` → `prefix` | ic zone or priority classification prefix to help dispatchers quic |
| HumanEval_29__p3 | kept | `prefix` → `prefix` |  with the specified classification prefix.⏎    ⏎    >>>filter_by_p |
| HumanEval_29__p3 | renamed | `filter_by_prefix` → `f` | classification prefix.⏎    ⏎    >>>filter_by_prefix([], 'a')⏎    []⏎    >>>f |
| HumanEval_29__p3 | renamed | `filter_by_prefix` → `f` | r_by_prefix([], 'a')⏎    []⏎    >>>filter_by_prefix(['abc', 'bcd', 'cde', 'a |
| HumanEval_29__p4 | kept | `prefix` → `prefix` | zone based on their route category prefix. The route identifiers f |
| HumanEval_29__p4 | kept | `prefix` → `prefix` | rdized naming convention where the prefix indicates the geographic |
| HumanEval_29__p4 | renamed | `filter_by_prefix` → `f` | ithin a specific area.⏎    ⏎    >>>filter_by_prefix([], 'a')⏎    []⏎    >>>f |
| HumanEval_29__p4 | renamed | `filter_by_prefix` → `f` | r_by_prefix([], 'a')⏎    []⏎    >>>filter_by_prefix(['abc', 'bcd', 'cde', 'a |
| HumanEval_29__p5 | renamed | `filter_by_prefix` → `f` | d on shared interests.⏎    ⏎    >>>filter_by_prefix([], 'a')⏎    []⏎    >>>f |
| HumanEval_29__p5 | renamed | `filter_by_prefix` → `f` | r_by_prefix([], 'a')⏎    []⏎    >>>filter_by_prefix(['abc', 'bcd', 'cde', 'a |
| HumanEval_30__orig | renamed | `get_positive` → `f` | itive numbers in the list.⏎    >>> get_positive([-1, 2, -4, 5, 6])⏎    [ |
| HumanEval_30__orig | renamed | `get_positive` → `f` | , -4, 5, 6])⏎    [2, 5, 6]⏎    >>> get_positive([5, 3, -5, 2, -3, 3, 9,  |
| HumanEval_30__p1 | renamed | `get_positive` → `f` | values in the dataset.⏎    ⏎    >>>get_positive([-1, 2, -4, 5, 6])⏎    [ |
| HumanEval_30__p1 | renamed | `get_positive` → `f` | 2, -4, 5, 6])⏎    [2, 5, 6]⏎    >>>get_positive([5, 3, -5, 2, -3, 3, 9,  |
| HumanEval_30__p2 | renamed | `get_positive` → `f` | for disease detection.⏎    ⏎    >>>get_positive([-1, 2, -4, 5, 6])⏎    [ |
| HumanEval_30__p2 | renamed | `get_positive` → `f` | 2, -4, 5, 6])⏎    [2, 5, 6]⏎    >>>get_positive([5, 3, -5, 2, -3, 3, 9,  |
| HumanEval_30__p3 | renamed | `get_positive` → `f` | mission risk analysis.⏎    ⏎    >>>get_positive([-1, 2, -4, 5, 6])⏎    [ |
| HumanEval_30__p3 | renamed | `get_positive` → `f` | 2, -4, 5, 6])⏎    [2, 5, 6]⏎    >>>get_positive([5, 3, -5, 2, -3, 3, 9,  |
| HumanEval_30__p4 | renamed | `get_positive` → `f` |  emergency department.⏎    ⏎    >>>get_positive([-1, 2, -4, 5, 6])⏎    [ |
| HumanEval_30__p4 | renamed | `get_positive` → `f` | 2, -4, 5, 6])⏎    [2, 5, 6]⏎    >>>get_positive([5, 3, -5, 2, -3, 3, 9,  |
| HumanEval_30__p5 | renamed | `get_positive` → `f` | ough the intersection.⏎    ⏎    >>>get_positive([-1, 2, -4, 5, 6])⏎    [ |
| HumanEval_30__p5 | renamed | `get_positive` → `f` | 2, -4, 5, 6])⏎    [2, 5, 6]⏎    >>>get_positive([5, 3, -5, 2, -3, 3, 9,  |
| HumanEval_31__orig | renamed | `is_prime` → `f` | rime, and false otherwise.⏎    >>> is_prime(6)⏎    False⏎    >>> is_ |
| HumanEval_31__orig | renamed | `is_prime` → `f` |  >>> is_prime(6)⏎    False⏎    >>> is_prime(101)⏎    True⏎    >>> is |
| HumanEval_31__orig | renamed | `is_prime` → `f` | >>> is_prime(101)⏎    True⏎    >>> is_prime(11)⏎    True⏎    >>> is_ |
| HumanEval_31__orig | renamed | `is_prime` → `f` |  >>> is_prime(11)⏎    True⏎    >>> is_prime(13441)⏎    True⏎    >>>  |
| HumanEval_31__orig | renamed | `is_prime` → `f` | > is_prime(13441)⏎    True⏎    >>> is_prime(61)⏎    True⏎    >>> is_ |
| HumanEval_31__orig | renamed | `is_prime` → `f` |  >>> is_prime(61)⏎    True⏎    >>> is_prime(4)⏎    False⏎    >>> is_ |
| HumanEval_31__orig | renamed | `is_prime` → `f` |  >>> is_prime(4)⏎    False⏎    >>> is_prime(1)⏎    False⏎    """ |
| HumanEval_31__p1 | renamed | `is_prime` → `f` | allocation strategies.⏎    ⏎    >>>is_prime(6)⏎    False⏎    >>>is_p |
| HumanEval_31__p1 | renamed | `is_prime` → `f` |    >>>is_prime(6)⏎    False⏎    >>>is_prime(101)⏎    True⏎    >>>is_ |
| HumanEval_31__p1 | renamed | `is_prime` → `f` |   >>>is_prime(101)⏎    True⏎    >>>is_prime(11)⏎    True⏎    >>>is_p |
| HumanEval_31__p1 | renamed | `is_prime` → `f` |    >>>is_prime(11)⏎    True⏎    >>>is_prime(13441)⏎    True⏎    >>>i |
| HumanEval_31__p1 | renamed | `is_prime` → `f` | >>>is_prime(13441)⏎    True⏎    >>>is_prime(61)⏎    True⏎    >>>is_p |
| HumanEval_31__p1 | renamed | `is_prime` → `f` |    >>>is_prime(61)⏎    True⏎    >>>is_prime(4)⏎    False⏎    >>>is_p |
| HumanEval_31__p1 | renamed | `is_prime` → `f` |    >>>is_prime(4)⏎    False⏎    >>>is_prime(1)⏎    False⏎    """ |
| HumanEval_31__p2 | renamed | `n` → `a` | arning concept at difficulty level n can be broken down into  |
| HumanEval_31__p2 | renamed | `n` → `a` | pt. The concept's difficulty level n is considered atomic (in |
| HumanEval_31__p2 | renamed | `is_prime` → `f` | , both greater than 1.⏎    ⏎    >>>is_prime(6)⏎    False⏎    >>>is_p |
| HumanEval_31__p2 | renamed | `is_prime` → `f` |    >>>is_prime(6)⏎    False⏎    >>>is_prime(101)⏎    True⏎    >>>is_ |
| HumanEval_31__p2 | renamed | `is_prime` → `f` |   >>>is_prime(101)⏎    True⏎    >>>is_prime(11)⏎    True⏎    >>>is_p |
| HumanEval_31__p2 | renamed | `is_prime` → `f` |    >>>is_prime(11)⏎    True⏎    >>>is_prime(13441)⏎    True⏎    >>>i |
| HumanEval_31__p2 | renamed | `is_prime` → `f` | >>>is_prime(13441)⏎    True⏎    >>>is_prime(61)⏎    True⏎    >>>is_p |
| HumanEval_31__p2 | renamed | `is_prime` → `f` |    >>>is_prime(61)⏎    True⏎    >>>is_prime(4)⏎    False⏎    >>>is_p |
| HumanEval_31__p2 | renamed | `is_prime` → `f` |    >>>is_prime(4)⏎    False⏎    >>>is_prime(1)⏎    False⏎    """ |
| HumanEval_31__p3 | renamed | `n` → `a` | posed bus route segment containing n stops can be optimally d |
| HumanEval_31__p3 | renamed | `is_prime` → `f` | be further subdivided.⏎    ⏎    >>>is_prime(6)⏎    False⏎    >>>is_p |
| HumanEval_31__p3 | renamed | `is_prime` → `f` |    >>>is_prime(6)⏎    False⏎    >>>is_prime(101)⏎    True⏎    >>>is_ |
| HumanEval_31__p3 | renamed | `is_prime` → `f` |   >>>is_prime(101)⏎    True⏎    >>>is_prime(11)⏎    True⏎    >>>is_p |
| HumanEval_31__p3 | renamed | `is_prime` → `f` |    >>>is_prime(11)⏎    True⏎    >>>is_prime(13441)⏎    True⏎    >>>i |
| HumanEval_31__p3 | renamed | `is_prime` → `f` | >>>is_prime(13441)⏎    True⏎    >>>is_prime(61)⏎    True⏎    >>>is_p |
| HumanEval_31__p3 | renamed | `is_prime` → `f` |    >>>is_prime(61)⏎    True⏎    >>>is_prime(4)⏎    False⏎    >>>is_p |
| HumanEval_31__p3 | renamed | `is_prime` → `f` |    >>>is_prime(4)⏎    False⏎    >>>is_prime(1)⏎    False⏎    """ |
| HumanEval_31__p4 | renamed | `is_prime` → `f` | imum route efficiency.⏎    ⏎    >>>is_prime(6)⏎    False⏎    >>>is_p |
| HumanEval_31__p4 | renamed | `is_prime` → `f` |    >>>is_prime(6)⏎    False⏎    >>>is_prime(101)⏎    True⏎    >>>is_ |
| HumanEval_31__p4 | renamed | `is_prime` → `f` |   >>>is_prime(101)⏎    True⏎    >>>is_prime(11)⏎    True⏎    >>>is_p |
| HumanEval_31__p4 | renamed | `is_prime` → `f` |    >>>is_prime(11)⏎    True⏎    >>>is_prime(13441)⏎    True⏎    >>>i |
| HumanEval_31__p4 | renamed | `is_prime` → `f` | >>>is_prime(13441)⏎    True⏎    >>>is_prime(61)⏎    True⏎    >>>is_p |
| HumanEval_31__p4 | renamed | `is_prime` → `f` |    >>>is_prime(61)⏎    True⏎    >>>is_prime(4)⏎    False⏎    >>>is_p |
| HumanEval_31__p4 | renamed | `is_prime` → `f` |    >>>is_prime(4)⏎    False⏎    >>>is_prime(1)⏎    False⏎    """ |
| HumanEval_31__p5 | renamed | `is_prime` → `f` | es across the network.⏎    ⏎    >>>is_prime(6)⏎    False⏎    >>>is_p |
| HumanEval_31__p5 | renamed | `is_prime` → `f` |    >>>is_prime(6)⏎    False⏎    >>>is_prime(101)⏎    True⏎    >>>is_ |
| HumanEval_31__p5 | renamed | `is_prime` → `f` |   >>>is_prime(101)⏎    True⏎    >>>is_prime(11)⏎    True⏎    >>>is_p |
| HumanEval_31__p5 | renamed | `is_prime` → `f` |    >>>is_prime(11)⏎    True⏎    >>>is_prime(13441)⏎    True⏎    >>>i |
| HumanEval_31__p5 | renamed | `is_prime` → `f` | >>>is_prime(13441)⏎    True⏎    >>>is_prime(61)⏎    True⏎    >>>is_p |
| HumanEval_31__p5 | renamed | `is_prime` → `f` |    >>>is_prime(61)⏎    True⏎    >>>is_prime(4)⏎    False⏎    >>>is_p |
| HumanEval_31__p5 | renamed | `is_prime` → `f` |    >>>is_prime(4)⏎    False⏎    >>>is_prime(1)⏎    False⏎    """ |
| HumanEval_33__orig | renamed | `l` → `a` | """This function takes a list l and returns a list l' su |
| HumanEval_33__orig | renamed | `l` → `a` | ' such that⏎    l' is identical to l in the indicies that are |
| HumanEval_33__orig | renamed | `l` → `a` | s of the corresponding indicies of l, but sorted.⏎    >>> sor |
| HumanEval_33__orig | renamed | `sort_third` → `f` | indicies of l, but sorted.⏎    >>> sort_third([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_33__orig | renamed | `sort_third` → `f` | d([1, 2, 3])⏎    [1, 2, 3]⏎    >>> sort_third([5, 6, 3, 4, 8, 9, 2])⏎  |
| HumanEval_33__p1 | renamed | `sort_third` → `f` | index in the sequence.⏎    ⏎    >>>sort_third([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_33__p1 | renamed | `sort_third` → `f` | rd([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_third([5, 6, 3, 4, 8, 9, 2])⏎  |
| HumanEval_33__p2 | renamed | `sort_third` → `f` |  priorities unchanged.⏎    ⏎    >>>sort_third([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_33__p2 | renamed | `sort_third` → `f` | rd([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_third([5, 6, 3, 4, 8, 9, 2])⏎  |
| HumanEval_33__p3 | renamed | `sort_third` → `f` | stop counts unchanged.⏎    ⏎    >>>sort_third([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_33__p3 | renamed | `sort_third` → `f` | rd([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_third([5, 6, 3, 4, 8, 9, 2])⏎  |
| HumanEval_33__p4 | renamed | `sort_third` → `f` | posts in between them.⏎    ⏎    >>>sort_third([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_33__p4 | renamed | `sort_third` → `f` | rd([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_third([5, 6, 3, 4, 8, 9, 2])⏎  |
| HumanEval_33__p5 | renamed | `sort_third` → `f` | one evaluation scores.⏎    ⏎    >>>sort_third([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_33__p5 | renamed | `sort_third` → `f` | rd([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_third([5, 6, 3, 4, 8, 9, 2])⏎  |
| HumanEval_36__orig | renamed | `n` → `a` | it 7 appears in integers less than n which are divisible by 1 |
| HumanEval_36__orig | renamed | `fizz_buzz` → `f` | are divisible by 11 or 13.⏎    >>> fizz_buzz(50)⏎    0⏎    >>> fizz_b |
| HumanEval_36__orig | renamed | `fizz_buzz` → `f` |    >>> fizz_buzz(50)⏎    0⏎    >>> fizz_buzz(78)⏎    2⏎    >>> fizz_b |
| HumanEval_36__orig | renamed | `fizz_buzz` → `f` |    >>> fizz_buzz(78)⏎    2⏎    >>> fizz_buzz(79)⏎    3⏎    """ |
| HumanEval_36__p1 | renamed | `n` → `a` | ems that contain numbers less than n, where each problem must |
| HumanEval_36__p1 | renamed | `fizz_buzz` → `f` | ent assessment system.⏎    ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_bu |
| HumanEval_36__p1 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_bu |
| HumanEval_36__p1 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_buzz(79)⏎    3⏎    """ |
| HumanEval_36__p2 | renamed | `n` → `a` | ned practice problem numbers up to n, considering only proble |
| HumanEval_36__p2 | renamed | `fizz_buzz` → `f` | ning path accordingly.⏎    ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_bu |
| HumanEval_36__p2 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_bu |
| HumanEval_36__p2 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_buzz(79)⏎    3⏎    """ |
| HumanEval_36__p3 | renamed | `n` → `a` |  system analyzing scores from 0 to n-1, determine how many ti |
| HumanEval_36__p3 | renamed | `fizz_buzz` → `f` | dit scoring algorithm.⏎    ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_bu |
| HumanEval_36__p3 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_bu |
| HumanEval_36__p3 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_buzz(79)⏎    3⏎    """ |
| HumanEval_36__p4 | renamed | `n` → `a` |  system with vehicle IDs from 1 to n, determine how many time |
| HumanEval_36__p4 | renamed | `fizz_buzz` → `f` | ffic zone assignments.⏎    ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_bu |
| HumanEval_36__p4 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_bu |
| HumanEval_36__p4 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_buzz(79)⏎    3⏎    """ |
| HumanEval_36__p5 | renamed | `n` → `a` | tial friend recommendations out of n total recommendations co |
| HumanEval_36__p5 | renamed | `fizz_buzz` → `f` | oritization algorithm.⏎    ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_bu |
| HumanEval_36__p5 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(50)⏎    0⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_bu |
| HumanEval_36__p5 | renamed | `fizz_buzz` → `f` | ⏎    >>>fizz_buzz(78)⏎    2⏎    >>>fizz_buzz(79)⏎    3⏎    """ |
| HumanEval_37__orig | renamed | `l` → `a` | """This function takes a list l and returns a list l' su |
| HumanEval_37__orig | renamed | `l` → `a` | ' such that⏎    l' is identical to l in the odd indicies, whi |
| HumanEval_37__orig | renamed | `l` → `a` | the values of the even indicies of l, but sorted.⏎    >>> sor |
| HumanEval_37__orig | renamed | `sort_even` → `f` | indicies of l, but sorted.⏎    >>> sort_even([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_37__orig | renamed | `sort_even` → `f` | n([1, 2, 3])⏎    [1, 2, 3]⏎    >>> sort_even([5, 6, 3, 4])⏎    [3, 6, |
| HumanEval_37__p1 | renamed | `sort_even` → `f` | e resource allocation.⏎    ⏎    >>>sort_even([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_37__p1 | renamed | `sort_even` → `f` | en([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_even([5, 6, 3, 4])⏎    [3, 6, |
| HumanEval_37__p2 | renamed | `sort_even` → `f` | ify capacity patterns.⏎    ⏎    >>>sort_even([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_37__p2 | renamed | `sort_even` → `f` | en([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_even([5, 6, 3, 4])⏎    [3, 6, |
| HumanEval_37__p3 | renamed | `sort_even` → `f` | friends (odd indices).⏎    ⏎    >>>sort_even([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_37__p3 | renamed | `sort_even` → `f` | en([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_even([5, 6, 3, 4])⏎    [3, 6, |
| HumanEval_37__p4 | renamed | `sort_even` → `f` | ent progress patterns.⏎    ⏎    >>>sort_even([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_37__p4 | renamed | `sort_even` → `f` | en([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_even([5, 6, 3, 4])⏎    [3, 6, |
| HumanEval_37__p5 | renamed | `sort_even` → `f` | ressive learning path.⏎    ⏎    >>>sort_even([1, 2, 3])⏎    [1, 2, 3] |
| HumanEval_37__p5 | renamed | `sort_even` → `f` | en([1, 2, 3])⏎    [1, 2, 3]⏎    >>>sort_even([5, 6, 3, 4])⏎    [3, 6, |
| HumanEval_39__orig | renamed | `n` → `a` | """⏎    prime_fib returns n-th number that is a Fibo |
| HumanEval_39__orig | renamed | `prime_fib` → `f` | """⏎    prime_fib returns n-th number that |
| HumanEval_39__orig | renamed | `prime_fib` → `f` | umber and it's also prime.⏎    >>> prime_fib(1)⏎    2⏎    >>> prime_f |
| HumanEval_39__orig | renamed | `prime_fib` → `f` |     >>> prime_fib(1)⏎    2⏎    >>> prime_fib(2)⏎    3⏎    >>> prime_f |
| HumanEval_39__orig | renamed | `prime_fib` → `f` |     >>> prime_fib(2)⏎    3⏎    >>> prime_fib(3)⏎    5⏎    >>> prime_f |
| HumanEval_39__orig | renamed | `prime_fib` → `f` |     >>> prime_fib(3)⏎    5⏎    >>> prime_fib(4)⏎    13⏎    >>> prime_ |
| HumanEval_39__orig | renamed | `prime_fib` → `f` |    >>> prime_fib(4)⏎    13⏎    >>> prime_fib(5)⏎    89⏎    """ |
| HumanEval_39__p1 | renamed | `n` → `a` | critical patients. For example, if n=3, the system should ret |
| HumanEval_39__p1 | renamed | `prime_fib` → `f` | l for that risk level.⏎    ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fi |
| HumanEval_39__p1 | renamed | `prime_fib` → `f` |  ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fi |
| HumanEval_39__p1 | renamed | `prime_fib` → `f` | 2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fi |
| HumanEval_39__p1 | renamed | `prime_fib` → `f` | 3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_f |
| HumanEval_39__p1 | renamed | `prime_fib` → `f` | ⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_fib(5)⏎    89⏎    """ |
| HumanEval_39__p2 | renamed | `n` → `a` | lement a function that returns the n-th transaction checkpoin |
| HumanEval_39__p2 | renamed | `prime_fib` → `f` | valid in the sequence.⏎    ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fi |
| HumanEval_39__p2 | renamed | `prime_fib` → `f` |  ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fi |
| HumanEval_39__p2 | renamed | `prime_fib` → `f` | 2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fi |
| HumanEval_39__p2 | renamed | `prime_fib` → `f` | 3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_f |
| HumanEval_39__p2 | renamed | `prime_fib` → `f` | ⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_fib(5)⏎    89⏎    """ |
| HumanEval_39__p3 | renamed | `n` → `a` | ive math learning module, find the n-th number that belongs t |
| HumanEval_39__p3 | renamed | `n` → `a` | nd the set of prime numbers, where n represents the current d |
| HumanEval_39__p3 | renamed | `prime_fib` → `f` | challenging exercises.⏎    ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fi |
| HumanEval_39__p3 | renamed | `prime_fib` → `f` |  ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fi |
| HumanEval_39__p3 | renamed | `prime_fib` → `f` | 2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fi |
| HumanEval_39__p3 | renamed | `prime_fib` → `f` | 3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_f |
| HumanEval_39__p3 | renamed | `prime_fib` → `f` | ⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_fib(5)⏎    89⏎    """ |
| HumanEval_39__p4 | renamed | `n` → `a` | onalized learning system, find the n-th milestone number that |
| HumanEval_39__p4 | renamed | `prime_fib` → `f` | r educational pathway.⏎    ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fi |
| HumanEval_39__p4 | renamed | `prime_fib` → `f` |  ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fi |
| HumanEval_39__p4 | renamed | `prime_fib` → `f` | 2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fi |
| HumanEval_39__p4 | renamed | `prime_fib` → `f` | 3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_f |
| HumanEval_39__p4 | renamed | `prime_fib` → `f` | ⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_fib(5)⏎    89⏎    """ |
| HumanEval_39__p5 | renamed | `n` → `a` | atient monitoring system, find the n-th critical monitoring i |
| HumanEval_39__p5 | renamed | `prime_fib` → `f` |  monitoring resources.⏎    ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fi |
| HumanEval_39__p5 | renamed | `prime_fib` → `f` |  ⏎    >>>prime_fib(1)⏎    2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fi |
| HumanEval_39__p5 | renamed | `prime_fib` → `f` | 2⏎    >>>prime_fib(2)⏎    3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fi |
| HumanEval_39__p5 | renamed | `prime_fib` → `f` | 3⏎    >>>prime_fib(3)⏎    5⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_f |
| HumanEval_39__p5 | renamed | `prime_fib` → `f` | ⏎    >>>prime_fib(4)⏎    13⏎    >>>prime_fib(5)⏎    89⏎    """ |
| HumanEval_40__orig | renamed | `triples_sum_to_zero` → `f` | """⏎    triples_sum_to_zero takes a list of integers |
| HumanEval_40__orig | renamed | `triples_sum_to_zero` → `f` | ero, and False otherwise.⏎⏎    >>> triples_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_40__orig | renamed | `triples_sum_to_zero` → `f` | ro([1, 3, 5, 0])⏎    False⏎    >>> triples_sum_to_zero([1, 3, -2, 1])⏎    True⏎ |
| HumanEval_40__orig | renamed | `triples_sum_to_zero` → `f` | ro([1, 3, -2, 1])⏎    True⏎    >>> triples_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_40__orig | renamed | `triples_sum_to_zero` → `f` | ro([1, 2, 3, 7])⏎    False⏎    >>> triples_sum_to_zero([2, 4, -5, 3, 9, 7])⏎    |
| HumanEval_40__orig | renamed | `triples_sum_to_zero` → `f` |  4, -5, 3, 9, 7])⏎    True⏎    >>> triples_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_40__p1 | renamed | `triples_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>triples_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_40__p1 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>triples_sum_to_zero([1, 3, -2, 1])⏎    True⏎ |
| HumanEval_40__p1 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, -2, 1])⏎    True⏎    >>>triples_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_40__p1 | renamed | `triples_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>triples_sum_to_zero([2, 4, -5, 3, 9, 7])⏎    |
| HumanEval_40__p1 | renamed | `triples_sum_to_zero` → `f` | , 4, -5, 3, 9, 7])⏎    True⏎    >>>triples_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_40__p2 | renamed | `triples_sum_to_zero` → `f` | e history sum to zero.⏎    ⏎    >>>triples_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_40__p2 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>triples_sum_to_zero([1, 3, -2, 1])⏎    True⏎ |
| HumanEval_40__p2 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, -2, 1])⏎    True⏎    >>>triples_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_40__p2 | renamed | `triples_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>triples_sum_to_zero([2, 4, -5, 3, 9, 7])⏎    |
| HumanEval_40__p2 | renamed | `triples_sum_to_zero` → `f` | , 4, -5, 3, 9, 7])⏎    True⏎    >>>triples_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_40__p3 | renamed | `triples_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>triples_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_40__p3 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>triples_sum_to_zero([1, 3, -2, 1])⏎    True⏎ |
| HumanEval_40__p3 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, -2, 1])⏎    True⏎    >>>triples_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_40__p3 | renamed | `triples_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>triples_sum_to_zero([2, 4, -5, 3, 9, 7])⏎    |
| HumanEval_40__p3 | renamed | `triples_sum_to_zero` → `f` | , 4, -5, 3, 9, 7])⏎    True⏎    >>>triples_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_40__p4 | renamed | `triples_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>triples_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_40__p4 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>triples_sum_to_zero([1, 3, -2, 1])⏎    True⏎ |
| HumanEval_40__p4 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, -2, 1])⏎    True⏎    >>>triples_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_40__p4 | renamed | `triples_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>triples_sum_to_zero([2, 4, -5, 3, 9, 7])⏎    |
| HumanEval_40__p4 | renamed | `triples_sum_to_zero` → `f` | , 4, -5, 3, 9, 7])⏎    True⏎    >>>triples_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_40__p5 | renamed | `triples_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>triples_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_40__p5 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>triples_sum_to_zero([1, 3, -2, 1])⏎    True⏎ |
| HumanEval_40__p5 | renamed | `triples_sum_to_zero` → `f` | ero([1, 3, -2, 1])⏎    True⏎    >>>triples_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_40__p5 | renamed | `triples_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>triples_sum_to_zero([2, 4, -5, 3, 9, 7])⏎    |
| HumanEval_40__p5 | renamed | `triples_sum_to_zero` → `f` | , 4, -5, 3, 9, 7])⏎    True⏎    >>>triples_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_41__orig | renamed | `n` → `a` | straight infinitely long line.⏎    n cars are driving left to |
| HumanEval_41__orig | renamed | `n` → `a` | simultaneously, a different set of n cars⏎    are driving rig |
| HumanEval_41__p1 | renamed | `n` → `a` | tween two major distribution hubs, n delivery trucks from the |
| HumanEval_41__p1 | renamed | `n` → `a` | Center are heading westbound while n trucks from the Western  |
| HumanEval_41__p2 | renamed | `n` → `a` |  through different phases of care. n patients are progressing |
| HumanEval_41__p2 | renamed | `n` → `a` | se (moving forward), while another n patients are in their fo |
| HumanEval_41__p3 | renamed | `n` → `a` | m the western distribution center, n delivery trucks are head |
| HumanEval_41__p3 | renamed | `n` → `a` | ng eastbound, while simultaneously n different trucks from th |
| HumanEval_41__p4 | renamed | `n` → `a` | educational program, two groups of n students each are progre |
| HumanEval_41__p5 | renamed | `n` → `a` | ling in both directions. Each day, n trucks from the Eastern  |
| HumanEval_41__p5 | renamed | `n` → `a` | tion Center travel westbound while n trucks from the Western  |
| HumanEval_41__p5 | renamed | `n` → `a` | ation. Given the number of trucks (n) traveling in each direc |
| HumanEval_43__orig | renamed | `pairs_sum_to_zero` → `f` | """⏎    pairs_sum_to_zero takes a list of integers |
| HumanEval_43__orig | renamed | `pairs_sum_to_zero` → `f` | zero, and False otherwise.⏎    >>> pairs_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_43__orig | renamed | `pairs_sum_to_zero` → `f` | ro([1, 3, 5, 0])⏎    False⏎    >>> pairs_sum_to_zero([1, 3, -2, 1])⏎    False |
| HumanEval_43__orig | renamed | `pairs_sum_to_zero` → `f` | o([1, 3, -2, 1])⏎    False⏎    >>> pairs_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_43__orig | renamed | `pairs_sum_to_zero` → `f` | ro([1, 2, 3, 7])⏎    False⏎    >>> pairs_sum_to_zero([2, 4, -5, 3, 5, 7])⏎    |
| HumanEval_43__orig | renamed | `pairs_sum_to_zero` → `f` |  4, -5, 3, 5, 7])⏎    True⏎    >>> pairs_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_43__p1 | renamed | `pairs_sum_to_zero` → `f` | oss different periods.⏎    ⏎    >>>pairs_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_43__p1 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>pairs_sum_to_zero([1, 3, -2, 1])⏎    False |
| HumanEval_43__p1 | renamed | `pairs_sum_to_zero` → `f` | ro([1, 3, -2, 1])⏎    False⏎    >>>pairs_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_43__p1 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>pairs_sum_to_zero([2, 4, -5, 3, 5, 7])⏎    |
| HumanEval_43__p1 | renamed | `pairs_sum_to_zero` → `f` | , 4, -5, 3, 5, 7])⏎    True⏎    >>>pairs_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_43__p2 | renamed | `pairs_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>pairs_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_43__p2 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>pairs_sum_to_zero([1, 3, -2, 1])⏎    False |
| HumanEval_43__p2 | renamed | `pairs_sum_to_zero` → `f` | ro([1, 3, -2, 1])⏎    False⏎    >>>pairs_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_43__p2 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>pairs_sum_to_zero([2, 4, -5, 3, 5, 7])⏎    |
| HumanEval_43__p2 | renamed | `pairs_sum_to_zero` → `f` | , 4, -5, 3, 5, 7])⏎    True⏎    >>>pairs_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_43__p3 | renamed | `pairs_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>pairs_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_43__p3 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>pairs_sum_to_zero([1, 3, -2, 1])⏎    False |
| HumanEval_43__p3 | renamed | `pairs_sum_to_zero` → `f` | ro([1, 3, -2, 1])⏎    False⏎    >>>pairs_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_43__p3 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>pairs_sum_to_zero([2, 4, -5, 3, 5, 7])⏎    |
| HumanEval_43__p3 | renamed | `pairs_sum_to_zero` → `f` | , 4, -5, 3, 5, 7])⏎    True⏎    >>>pairs_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_43__p4 | renamed | `pairs_sum_to_zero` → `f` | ly disease indicators.⏎    ⏎    >>>pairs_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_43__p4 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>pairs_sum_to_zero([1, 3, -2, 1])⏎    False |
| HumanEval_43__p4 | renamed | `pairs_sum_to_zero` → `f` | ro([1, 3, -2, 1])⏎    False⏎    >>>pairs_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_43__p4 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>pairs_sum_to_zero([2, 4, -5, 3, 5, 7])⏎    |
| HumanEval_43__p4 | renamed | `pairs_sum_to_zero` → `f` | , 4, -5, 3, 5, 7])⏎    True⏎    >>>pairs_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_43__p5 | renamed | `pairs_sum_to_zero` → `f` | , and False otherwise.⏎    ⏎    >>>pairs_sum_to_zero([1, 3, 5, 0])⏎    False⏎ |
| HumanEval_43__p5 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 3, 5, 0])⏎    False⏎    >>>pairs_sum_to_zero([1, 3, -2, 1])⏎    False |
| HumanEval_43__p5 | renamed | `pairs_sum_to_zero` → `f` | ro([1, 3, -2, 1])⏎    False⏎    >>>pairs_sum_to_zero([1, 2, 3, 7])⏎    False⏎ |
| HumanEval_43__p5 | renamed | `pairs_sum_to_zero` → `f` | ero([1, 2, 3, 7])⏎    False⏎    >>>pairs_sum_to_zero([2, 4, -5, 3, 5, 7])⏎    |
| HumanEval_43__p5 | renamed | `pairs_sum_to_zero` → `f` | , 4, -5, 3, 5, 7])⏎    True⏎    >>>pairs_sum_to_zero([1])⏎    False⏎    """ |
| HumanEval_44__orig | renamed | `x` → `a` | nge numerical base of input number x to base.⏎    return stri |
| HumanEval_44__orig | kept | `base` → `base` | """Change numerical base of input number x to bas |
| HumanEval_44__orig | renamed | `base` → `b` | umerical base of input number x to base.⏎    return string repre |
| HumanEval_44__orig | kept | `base` → `base` | entation after the conversion.⏎    base numbers are less than 10 |
| HumanEval_44__orig | renamed | `change_base` → `f` |  numbers are less than 10.⏎    >>> change_base(8, 3)⏎    '22'⏎    >>> c |
| HumanEval_44__orig | renamed | `change_base` → `f` | change_base(8, 3)⏎    '22'⏎    >>> change_base(8, 2)⏎    '1000'⏎    >>> |
| HumanEval_44__orig | renamed | `change_base` → `f` | ange_base(8, 2)⏎    '1000'⏎    >>> change_base(7, 2)⏎    '111'⏎    """ |
| HumanEval_44__p1 | kept | `base` → `base` | in decimal format and the required base format used by the legac |
| HumanEval_44__p1 | kept | `base` → `base` | the vehicle count to the specified base format. The legacy syste |
| HumanEval_44__p1 | kept | `base` → `base` |  The legacy system only works with base numbers less than 10 for |
| HumanEval_44__p1 | renamed | `change_base` → `f` | et management network.⏎    ⏎    >>>change_base(8, 3)⏎    '22'⏎    >>>ch |
| HumanEval_44__p1 | renamed | `change_base` → `f` | >change_base(8, 3)⏎    '22'⏎    >>>change_base(8, 2)⏎    '1000'⏎    >>> |
| HumanEval_44__p1 | renamed | `change_base` → `f` | hange_base(8, 2)⏎    '1000'⏎    >>>change_base(7, 2)⏎    '111'⏎    """ |
| HumanEval_44__p2 | kept | `base` → `base` |  number and the required numerical base format of the receiving  |
| HumanEval_44__p2 | kept | `base` → `base` | uivalent representation in the new base format. The target base  |
| HumanEval_44__p2 | kept | `base` → `base` | in the new base format. The target base format will always be le |
| HumanEval_44__p2 | renamed | `change_base` → `f` | l information systems.⏎    ⏎    >>>change_base(8, 3)⏎    '22'⏎    >>>ch |
| HumanEval_44__p2 | renamed | `change_base` → `f` | >change_base(8, 3)⏎    '22'⏎    >>>change_base(8, 2)⏎    '1000'⏎    >>> |
| HumanEval_44__p2 | renamed | `change_base` → `f` | hange_base(8, 2)⏎    '1000'⏎    >>>change_base(7, 2)⏎    '111'⏎    """ |
| HumanEval_44__p3 | kept | `base` → `base` |  number and the required numerical base system of the target pla |
| HumanEval_44__p3 | kept | `base` → `base` |  of the target platform (where the base is always less than 10), |
| HumanEval_44__p3 | kept | `base` → `base` | nt representation in the specified base. The converted identifie |
| HumanEval_44__p3 | renamed | `change_base` → `f` |  the delivery network.⏎    ⏎    >>>change_base(8, 3)⏎    '22'⏎    >>>ch |
| HumanEval_44__p3 | renamed | `change_base` → `f` | >change_base(8, 3)⏎    '22'⏎    >>>change_base(8, 2)⏎    '1000'⏎    >>> |
| HumanEval_44__p3 | renamed | `change_base` → `f` | hange_base(8, 2)⏎    '1000'⏎    >>>change_base(7, 2)⏎    '111'⏎    """ |
| HumanEval_44__p4 | kept | `base` → `base` | cal answer into a different number base to evaluate their unders |
| HumanEval_44__p4 | kept | `base` → `base` | d convert it to a specified target base between 2 and 9. The con |
| HumanEval_44__p4 | renamed | `change_base` → `f` | mathematics education.⏎    ⏎    >>>change_base(8, 3)⏎    '22'⏎    >>>ch |
| HumanEval_44__p4 | renamed | `change_base` → `f` | >change_base(8, 3)⏎    '22'⏎    >>>change_base(8, 2)⏎    '1000'⏎    >>> |
| HumanEval_44__p4 | renamed | `change_base` → `f` | hange_base(8, 2)⏎    '1000'⏎    >>>change_base(7, 2)⏎    '111'⏎    """ |
| HumanEval_44__p5 | kept | `base` → `base` | t as specified by the department's base number system. The conve |
| HumanEval_44__p5 | kept | `base` → `base` | toring equipment. The department's base system will always be le |
| HumanEval_44__p5 | renamed | `change_base` → `f` | nthly tracking cycles.⏎    ⏎    >>>change_base(8, 3)⏎    '22'⏎    >>>ch |
| HumanEval_44__p5 | renamed | `change_base` → `f` | >change_base(8, 3)⏎    '22'⏎    >>>change_base(8, 2)⏎    '1000'⏎    >>> |
| HumanEval_44__p5 | renamed | `change_base` → `f` | hange_base(8, 2)⏎    '1000'⏎    >>>change_base(7, 2)⏎    '111'⏎    """ |
| HumanEval_45__orig | renamed | `triangle_area` → `f` | eturn area for a triangle.⏎    >>> triangle_area(5, 3)⏎    7.5⏎    """ |
| HumanEval_45__p1 | renamed | `triangle_area` → `f` | his triangular region.⏎    ⏎    >>>triangle_area(5, 3)⏎    7.5⏎    """ |
| HumanEval_45__p2 | renamed | `triangle_area` → `f` | imal space allocation.⏎    ⏎    >>>triangle_area(5, 3)⏎    7.5⏎    """ |
| HumanEval_45__p3 | renamed | `triangle_area` → `f` |  geometric principles.⏎    ⏎    >>>triangle_area(5, 3)⏎    7.5⏎    """ |
| HumanEval_45__p4 | renamed | `triangle_area` → `f` |  distancing protocols.⏎    ⏎    >>>triangle_area(5, 3)⏎    7.5⏎    """ |
| HumanEval_45__p5 | renamed | `triangle_area` → `f` | ght from base to apex.⏎    ⏎    >>>triangle_area(5, 3)⏎    7.5⏎    """ |
| HumanEval_46__orig | renamed | `n` → `a` | (2) -> 2⏎    fib4(3) -> 0⏎    fib4(n) -> fib4(n-1) + fib4(n-2 |
| HumanEval_46__orig | renamed | `n` → `a` |   fib4(3) -> 0⏎    fib4(n) -> fib4(n-1) + fib4(n-2) + fib4(n- |
| HumanEval_46__orig | renamed | `n` → `a` |  0⏎    fib4(n) -> fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n- |
| HumanEval_46__orig | renamed | `n` → `a` | n) -> fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4).⏎    Plea |
| HumanEval_46__orig | renamed | `n` → `a` | -1) + fib4(n-2) + fib4(n-3) + fib4(n-4).⏎    Please write a f |
| HumanEval_46__orig | renamed | `n` → `a` | unction to efficiently compute the n-th element of the fib4 n |
| HumanEval_46__orig | renamed | `fib4` → `f` | ece that's defined as follows:⏎    fib4(0) -> 0⏎    fib4(1) -> 0 |
| HumanEval_46__orig | renamed | `fib4` → `f` | d as follows:⏎    fib4(0) -> 0⏎    fib4(1) -> 0⏎    fib4(2) -> 2 |
| HumanEval_46__orig | renamed | `fib4` → `f` |  fib4(0) -> 0⏎    fib4(1) -> 0⏎    fib4(2) -> 2⏎    fib4(3) -> 0 |
| HumanEval_46__orig | renamed | `fib4` → `f` |  fib4(1) -> 0⏎    fib4(2) -> 2⏎    fib4(3) -> 0⏎    fib4(n) -> f |
| HumanEval_46__orig | renamed | `fib4` → `f` |  fib4(2) -> 2⏎    fib4(3) -> 0⏎    fib4(n) -> fib4(n-1) + fib4(n |
| HumanEval_46__orig | renamed | `fib4` → `f` |  2⏎    fib4(3) -> 0⏎    fib4(n) -> fib4(n-1) + fib4(n-2) + fib4( |
| HumanEval_46__orig | renamed | `fib4` → `f` | 3) -> 0⏎    fib4(n) -> fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4( |
| HumanEval_46__orig | renamed | `fib4` → `f` | fib4(n) -> fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4).⏎    Pl |
| HumanEval_46__orig | renamed | `fib4` → `f` | ib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4).⏎    Please write a |
| HumanEval_46__orig | renamed | `fib4` → `f` | ly compute the n-th element of the fib4 number sequence.  Do not |
| HumanEval_46__orig | renamed | `fib4` → `f` | ce.  Do not use recursion.⏎    >>> fib4(5)⏎    4⏎    >>> fib4(6) |
| HumanEval_46__orig | renamed | `fib4` → `f` | ion.⏎    >>> fib4(5)⏎    4⏎    >>> fib4(6)⏎    8⏎    >>> fib4(7) |
| HumanEval_46__orig | renamed | `fib4` → `f` |    4⏎    >>> fib4(6)⏎    8⏎    >>> fib4(7)⏎    14⏎    """ |
| HumanEval_46__p1 | renamed | `n` → `a` |  savings. For any subsequent month n, the recommended savings |
| HumanEval_46__p1 | renamed | `n` → `a` |  four months. Given a future month n, develop an efficient al |
| HumanEval_46__p1 | renamed | `fib4` → `f` | thout using recursion.⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎ |
| HumanEval_46__p1 | renamed | `fib4` → `f` | .⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎ |
| HumanEval_46__p1 | renamed | `fib4` → `f` | ⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎    14⏎    """ |
| HumanEval_46__p2 | renamed | `n` → `a` |  0. Given a target future interval n, develop an efficient al |
| HumanEval_46__p2 | renamed | `fib4` → `f` |  specific time period.⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎ |
| HumanEval_46__p2 | renamed | `fib4` → `f` | .⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎ |
| HumanEval_46__p2 | renamed | `fib4` → `f` | ⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎    14⏎    """ |
| HumanEval_46__p3 | renamed | `fib4` → `f` |  of loan applications.⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎ |
| HumanEval_46__p3 | renamed | `fib4` → `f` | .⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎ |
| HumanEval_46__p3 | renamed | `fib4` → `f` | ⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎    14⏎    """ |
| HumanEval_46__p4 | renamed | `n` → `a` | e visits. For any subsequent visit n, the risk score is calcu |
| HumanEval_46__p4 | renamed | `n` → `a` |  four most recent previous visits (n-1, n-2, n-3, and n-4). G |
| HumanEval_46__p4 | renamed | `n` → `a` |  most recent previous visits (n-1, n-2, n-3, and n-4). Given  |
| HumanEval_46__p4 | renamed | `n` → `a` |  recent previous visits (n-1, n-2, n-3, and n-4). Given a pat |
| HumanEval_46__p4 | renamed | `n` → `a` | revious visits (n-1, n-2, n-3, and n-4). Given a patient's vi |
| HumanEval_46__p4 | renamed | `n` → `a` | 4). Given a patient's visit number n, develop an efficient al |
| HumanEval_46__p4 | renamed | `fib4` → `f` | thout using recursion.⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎ |
| HumanEval_46__p4 | renamed | `fib4` → `f` | .⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎ |
| HumanEval_46__p4 | renamed | `fib4` → `f` | ⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎    14⏎    """ |
| HumanEval_46__p5 | renamed | `n` → `a` | for the first four readings. Given n consecutive vital sign r |
| HumanEval_46__p5 | renamed | `fib4` → `f` | tient monitoring data.⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎ |
| HumanEval_46__p5 | renamed | `fib4` → `f` | .⏎    ⏎    >>>fib4(5)⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎ |
| HumanEval_46__p5 | renamed | `fib4` → `f` | ⏎    4⏎    >>>fib4(6)⏎    8⏎    >>>fib4(7)⏎    14⏎    """ |
| HumanEval_48__orig | renamed | `is_palindrome` → `f` | ven string is a palindrome⏎    >>> is_palindrome('')⏎    True⏎    >>> is_ |
| HumanEval_48__orig | renamed | `is_palindrome` → `f` | is_palindrome('')⏎    True⏎    >>> is_palindrome('aba')⏎    True⏎    >>>  |
| HumanEval_48__orig | renamed | `is_palindrome` → `f` | palindrome('aba')⏎    True⏎    >>> is_palindrome('aaaaa')⏎    True⏎    >> |
| HumanEval_48__orig | renamed | `is_palindrome` → `f` | lindrome('aaaaa')⏎    True⏎    >>> is_palindrome('zbcd')⏎    False⏎    "" |
| HumanEval_48__p1 | renamed | `is_palindrome` → `f` |  management standards.⏎    ⏎    >>>is_palindrome('')⏎    True⏎    >>>is_p |
| HumanEval_48__p1 | renamed | `is_palindrome` → `f` | >is_palindrome('')⏎    True⏎    >>>is_palindrome('aba')⏎    True⏎    >>>i |
| HumanEval_48__p1 | renamed | `is_palindrome` → `f` | _palindrome('aba')⏎    True⏎    >>>is_palindrome('aaaaa')⏎    True⏎    >> |
| HumanEval_48__p1 | renamed | `is_palindrome` → `f` | alindrome('aaaaa')⏎    True⏎    >>>is_palindrome('zbcd')⏎    False⏎    "" |
| HumanEval_48__p2 | renamed | `is_palindrome` → `f` | es for each direction.⏎    ⏎    >>>is_palindrome('')⏎    True⏎    >>>is_p |
| HumanEval_48__p2 | renamed | `is_palindrome` → `f` | >is_palindrome('')⏎    True⏎    >>>is_palindrome('aba')⏎    True⏎    >>>i |
| HumanEval_48__p2 | renamed | `is_palindrome` → `f` | _palindrome('aba')⏎    True⏎    >>>is_palindrome('aaaaa')⏎    True⏎    >> |
| HumanEval_48__p2 | renamed | `is_palindrome` → `f` | alindrome('aaaaa')⏎    True⏎    >>>is_palindrome('zbcd')⏎    False⏎    "" |
| HumanEval_48__p3 | renamed | `is_palindrome` → `f` | in social media feeds.⏎    ⏎    >>>is_palindrome('')⏎    True⏎    >>>is_p |
| HumanEval_48__p3 | renamed | `is_palindrome` → `f` | >is_palindrome('')⏎    True⏎    >>>is_palindrome('aba')⏎    True⏎    >>>i |
| HumanEval_48__p3 | renamed | `is_palindrome` → `f` | _palindrome('aba')⏎    True⏎    >>>is_palindrome('aaaaa')⏎    True⏎    >> |
| HumanEval_48__p3 | renamed | `is_palindrome` → `f` | alindrome('aaaaa')⏎    True⏎    >>>is_palindrome('zbcd')⏎    False⏎    "" |
| HumanEval_48__p4 | renamed | `is_palindrome` → `f` | security verification.⏎    ⏎    >>>is_palindrome('')⏎    True⏎    >>>is_p |
| HumanEval_48__p4 | renamed | `is_palindrome` → `f` | >is_palindrome('')⏎    True⏎    >>>is_palindrome('aba')⏎    True⏎    >>>i |
| HumanEval_48__p4 | renamed | `is_palindrome` → `f` | _palindrome('aba')⏎    True⏎    >>>is_palindrome('aaaaa')⏎    True⏎    >> |
| HumanEval_48__p4 | renamed | `is_palindrome` → `f` | alindrome('aaaaa')⏎    True⏎    >>>is_palindrome('zbcd')⏎    False⏎    "" |
| HumanEval_48__p5 | renamed | `is_palindrome` → `f` | orwards and backwards.⏎    ⏎    >>>is_palindrome('')⏎    True⏎    >>>is_p |
| HumanEval_48__p5 | renamed | `is_palindrome` → `f` | >is_palindrome('')⏎    True⏎    >>>is_palindrome('aba')⏎    True⏎    >>>i |
| HumanEval_48__p5 | renamed | `is_palindrome` → `f` | _palindrome('aba')⏎    True⏎    >>>is_palindrome('aaaaa')⏎    True⏎    >> |
| HumanEval_48__p5 | renamed | `is_palindrome` → `f` | alindrome('aaaaa')⏎    True⏎    >>>is_palindrome('zbcd')⏎    False⏎    "" |
| HumanEval_49__orig | renamed | `n` → `a` | """Return 2^n modulo p (be aware of nu |
| HumanEval_49__orig | renamed | `p` → `b` | """Return 2^n modulo p (be aware of numerics).⏎ |
| HumanEval_49__orig | renamed | `modp` → `f` |  p (be aware of numerics).⏎    >>> modp(3, 5)⏎    3⏎    >>> modp |
| HumanEval_49__orig | renamed | `modp` → `f` | .⏎    >>> modp(3, 5)⏎    3⏎    >>> modp(1101, 101)⏎    2⏎    >>> |
| HumanEval_49__orig | renamed | `modp` → `f` |  >>> modp(1101, 101)⏎    2⏎    >>> modp(0, 101)⏎    1⏎    >>> mo |
| HumanEval_49__orig | renamed | `modp` → `f` |     >>> modp(0, 101)⏎    1⏎    >>> modp(3, 11)⏎    8⏎    >>> mod |
| HumanEval_49__orig | renamed | `modp` → `f` | ⏎    >>> modp(3, 11)⏎    8⏎    >>> modp(100, 101)⏎    1⏎    """ |
| HumanEval_49__p1 | renamed | `n` → `a` | r of emergency room patients after n doubling cycles of arriv |
| HumanEval_49__p1 | renamed | `n` → `a` |  account for exponential growth (2^n) while ensuring the fina |
| HumanEval_49__p1 | renamed | `p` → `b` |  hospital's maximum capacity limit p, where the result repres |
| HumanEval_49__p1 | renamed | `p` → `b` | esource constraints through modulo p operation.⏎    ⏎    >>>m |
| HumanEval_49__p1 | renamed | `modp` → `f` | gh modulo p operation.⏎    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp( |
| HumanEval_49__p1 | renamed | `modp` → `f` |    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp(1101, 101)⏎    2⏎    >>> |
| HumanEval_49__p1 | renamed | `modp` → `f` |    >>>modp(1101, 101)⏎    2⏎    >>>modp(0, 101)⏎    1⏎    >>>mod |
| HumanEval_49__p1 | renamed | `modp` → `f` | 2⏎    >>>modp(0, 101)⏎    1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp |
| HumanEval_49__p1 | renamed | `modp` → `f` |  1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp(100, 101)⏎    1⏎    """ |
| HumanEval_49__p2 | renamed | `n` → `a` | sible delivery route combinations (n) for a fleet of vehicles |
| HumanEval_49__p2 | renamed | `n` → `a` | ique route patterns by computing 2^n modulo p to optimize the |
| HumanEval_49__p2 | renamed | `n` → `a` | lution must handle large values of n efficiently to accommoda |
| HumanEval_49__p2 | renamed | `p` → `b` | e patterns by computing 2^n modulo p to optimize the route di |
| HumanEval_49__p2 | renamed | `modp` → `f` | ive delivery networks.⏎    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp( |
| HumanEval_49__p2 | renamed | `modp` → `f` |    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp(1101, 101)⏎    2⏎    >>> |
| HumanEval_49__p2 | renamed | `modp` → `f` |    >>>modp(1101, 101)⏎    2⏎    >>>modp(0, 101)⏎    1⏎    >>>mod |
| HumanEval_49__p2 | renamed | `modp` → `f` | 2⏎    >>>modp(0, 101)⏎    1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp |
| HumanEval_49__p2 | renamed | `modp` → `f` |  1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp(100, 101)⏎    1⏎    """ |
| HumanEval_49__p3 | renamed | `n` → `a` |    Given the number of days ahead (n) for patient admission f |
| HumanEval_49__p3 | renamed | `n` → `a` | an exponential growth pattern of 2^n, ensuring the result sta |
| HumanEval_49__p3 | renamed | `p` → `b` | the total available hospital beds (p), calculate the projecte |
| HumanEval_49__p3 | renamed | `p` → `b` | actual bed capacity through modulo p. The calculation must ac |
| HumanEval_49__p3 | renamed | `modp` → `f` | for resource planning.⏎    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp( |
| HumanEval_49__p3 | renamed | `modp` → `f` |    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp(1101, 101)⏎    2⏎    >>> |
| HumanEval_49__p3 | renamed | `modp` → `f` |    >>>modp(1101, 101)⏎    2⏎    >>>modp(0, 101)⏎    1⏎    >>>mod |
| HumanEval_49__p3 | renamed | `modp` → `f` | 2⏎    >>>modp(0, 101)⏎    1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp |
| HumanEval_49__p3 | renamed | `modp` → `f` |  1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp(100, 101)⏎    1⏎    """ |
| HumanEval_49__p4 | renamed | `n` → `a` | ere the base risk factor compounds n times over the loan term |
| HumanEval_49__p4 | renamed | `n` → `a` | e. The risk score is computed as 2^n mod p, where n is the nu |
| HumanEval_49__p4 | renamed | `n` → `a` | re is computed as 2^n mod p, where n is the number of compoun |
| HumanEval_49__p4 | renamed | `p` → `b` | g the bank's cryptographic modulus p to prevent overflow and  |
| HumanEval_49__p4 | renamed | `p` → `b` |  risk score is computed as 2^n mod p, where n is the number o |
| HumanEval_49__p4 | renamed | `p` → `b` |  number of compounding periods and p is the bank's security m |
| HumanEval_49__p4 | renamed | `modp` → `f` | ity modulus parameter.⏎    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp( |
| HumanEval_49__p4 | renamed | `modp` → `f` |    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp(1101, 101)⏎    2⏎    >>> |
| HumanEval_49__p4 | renamed | `modp` → `f` |    >>>modp(1101, 101)⏎    2⏎    >>>modp(0, 101)⏎    1⏎    >>>mod |
| HumanEval_49__p4 | renamed | `modp` → `f` | 2⏎    >>>modp(0, 101)⏎    1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp |
| HumanEval_49__p4 | renamed | `modp` → `f` |  1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp(100, 101)⏎    1⏎    """ |
| HumanEval_49__p5 | renamed | `n` → `a` | nsecutive suspicious transactions (n) detected in a banking s |
| HumanEval_49__p5 | renamed | `n` → `a` | alculate the fraud risk score as 2^n, but normalize it within |
| HumanEval_49__p5 | renamed | `n` → `a` | d risk score must be computed as 2^n modulo p to fit within t |
| HumanEval_49__p5 | renamed | `p` → `b` | ithin the system's threshold limit p to prevent overflow whil |
| HumanEval_49__p5 | renamed | `p` → `b` | ore must be computed as 2^n modulo p to fit within the bank's |
| HumanEval_49__p5 | renamed | `modp` → `f` | monitoring parameters.⏎    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp( |
| HumanEval_49__p5 | renamed | `modp` → `f` |    ⏎    >>>modp(3, 5)⏎    3⏎    >>>modp(1101, 101)⏎    2⏎    >>> |
| HumanEval_49__p5 | renamed | `modp` → `f` |    >>>modp(1101, 101)⏎    2⏎    >>>modp(0, 101)⏎    1⏎    >>>mod |
| HumanEval_49__p5 | renamed | `modp` → `f` | 2⏎    >>>modp(0, 101)⏎    1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp |
| HumanEval_49__p5 | renamed | `modp` → `f` |  1⏎    >>>modp(3, 11)⏎    8⏎    >>>modp(100, 101)⏎    1⏎    """ |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | """⏎    remove_vowels is a function that takes |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | rns string without vowels.⏎    >>> remove_vowels('')⏎    ''⏎    >>> remov |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | > remove_vowels('')⏎    ''⏎    >>> remove_vowels("abcdef\nghijklm")⏎    ' |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | ijklm")⏎    'bcdf\nghjklm'⏎    >>> remove_vowels('abcdef')⏎    'bcdf'⏎    |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | owels('abcdef')⏎    'bcdf'⏎    >>> remove_vowels('aaaaa')⏎    ''⏎    >>>  |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | ove_vowels('aaaaa')⏎    ''⏎    >>> remove_vowels('aaBAA')⏎    'B'⏎    >>> |
| HumanEval_51__orig | renamed | `remove_vowels` → `f` | ve_vowels('aaBAA')⏎    'B'⏎    >>> remove_vowels('zbcd')⏎    'zbcd'⏎    " |
| HumanEval_51__p1 | kept | `text` → `text` | e and removing all vowels from the text, leaving only consonant  |
| HumanEval_51__p1 | kept | `text` → `text` | s. The function should process any text input and maintain spaci |
| HumanEval_51__p1 | renamed | `remove_vowels` → `f` | u) regardless of case.⏎    ⏎    >>>remove_vowels('')⏎    ''⏎    >>>remove |
| HumanEval_51__p1 | renamed | `remove_vowels` → `f` | >>>remove_vowels('')⏎    ''⏎    >>>remove_vowels('abcdef')⏎    'bcdf'⏎    |
| HumanEval_51__p1 | renamed | `remove_vowels` → `f` | vowels('abcdef')⏎    'bcdf'⏎    >>>remove_vowels('aaaaa')⏎    ''⏎    >>>r |
| HumanEval_51__p1 | renamed | `remove_vowels` → `f` | move_vowels('aaaaa')⏎    ''⏎    >>>remove_vowels('aaBAA')⏎    'B'⏎    >>> |
| HumanEval_51__p1 | renamed | `remove_vowels` → `f` | ove_vowels('aaBAA')⏎    'B'⏎    >>>remove_vowels('zbcd')⏎    'zbcd'⏎    " |
| HumanEval_51__p2 | kept | `text` → `text` | """⏎    Design a text simplification function  |
| HumanEval_51__p2 | renamed | `remove_vowels` → `f` | erns more efficiently.⏎    ⏎    >>>remove_vowels('')⏎    ''⏎    >>>remove |
| HumanEval_51__p2 | renamed | `remove_vowels` → `f` | >>>remove_vowels('')⏎    ''⏎    >>>remove_vowels('abcdef')⏎    'bcdf'⏎    |
| HumanEval_51__p2 | renamed | `remove_vowels` → `f` | vowels('abcdef')⏎    'bcdf'⏎    >>>remove_vowels('aaaaa')⏎    ''⏎    >>>r |
| HumanEval_51__p2 | renamed | `remove_vowels` → `f` | move_vowels('aaaaa')⏎    ''⏎    >>>remove_vowels('aaBAA')⏎    'B'⏎    >>> |
| HumanEval_51__p2 | renamed | `remove_vowels` → `f` | ove_vowels('aaBAA')⏎    'B'⏎    >>>remove_vowels('zbcd')⏎    'zbcd'⏎    " |
| HumanEval_51__p3 | kept | `text` → `text` | pecial characters or spaces in the text while eliminating all vo |
| HumanEval_51__p3 | renamed | `remove_vowels` → `f` | u) regardless of case.⏎    ⏎    >>>remove_vowels('')⏎    ''⏎    >>>remove |
| HumanEval_51__p3 | renamed | `remove_vowels` → `f` | >>>remove_vowels('')⏎    ''⏎    >>>remove_vowels('abcdef')⏎    'bcdf'⏎    |
| HumanEval_51__p3 | renamed | `remove_vowels` → `f` | vowels('abcdef')⏎    'bcdf'⏎    >>>remove_vowels('aaaaa')⏎    ''⏎    >>>r |
| HumanEval_51__p3 | renamed | `remove_vowels` → `f` | move_vowels('aaaaa')⏎    ''⏎    >>>remove_vowels('aaBAA')⏎    'B'⏎    >>> |
| HumanEval_51__p3 | renamed | `remove_vowels` → `f` | ove_vowels('aaBAA')⏎    'B'⏎    >>>remove_vowels('zbcd')⏎    'zbcd'⏎    " |
| HumanEval_51__p4 | kept | `text` → `text` | ment system that processes student text submissions by removing  |
| HumanEval_51__p4 | kept | `text` → `text` | removing all vowels from the input text, helping students unders |
| HumanEval_51__p4 | kept | `text` → `text` | function should accept any written text submission and return th |
| HumanEval_51__p4 | kept | `text` → `text` | ext submission and return the same text with all vowels (a, e, i |
| HumanEval_51__p4 | renamed | `remove_vowels` → `f` | nd special characters.⏎    ⏎    >>>remove_vowels('')⏎    ''⏎    >>>remove |
| HumanEval_51__p4 | renamed | `remove_vowels` → `f` | >>>remove_vowels('')⏎    ''⏎    >>>remove_vowels('abcdef')⏎    'bcdf'⏎    |
| HumanEval_51__p4 | renamed | `remove_vowels` → `f` | vowels('abcdef')⏎    'bcdf'⏎    >>>remove_vowels('aaaaa')⏎    ''⏎    >>>r |
| HumanEval_51__p4 | renamed | `remove_vowels` → `f` | move_vowels('aaaaa')⏎    ''⏎    >>>remove_vowels('aaBAA')⏎    'B'⏎    >>> |
| HumanEval_51__p4 | renamed | `remove_vowels` → `f` | ove_vowels('aaBAA')⏎    'B'⏎    >>>remove_vowels('zbcd')⏎    'zbcd'⏎    " |
| HumanEval_51__p5 | renamed | `remove_vowels` → `f` |  their original order.⏎    ⏎    >>>remove_vowels('')⏎    ''⏎    >>>remove |
| HumanEval_51__p5 | renamed | `remove_vowels` → `f` | >>>remove_vowels('')⏎    ''⏎    >>>remove_vowels('abcdef')⏎    'bcdf'⏎    |
| HumanEval_51__p5 | renamed | `remove_vowels` → `f` | vowels('abcdef')⏎    'bcdf'⏎    >>>remove_vowels('aaaaa')⏎    ''⏎    >>>r |
| HumanEval_51__p5 | renamed | `remove_vowels` → `f` | move_vowels('aaaaa')⏎    ''⏎    >>>remove_vowels('aaBAA')⏎    'B'⏎    >>> |
| HumanEval_51__p5 | renamed | `remove_vowels` → `f` | ove_vowels('aaBAA')⏎    'B'⏎    >>>remove_vowels('zbcd')⏎    'zbcd'⏎    " |
| HumanEval_54__orig | renamed | `same_chars` → `f` |  have the same characters.⏎    >>> same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__orig | renamed | `same_chars` → `f` | zzzzzzzddeddabc')⏎    True⏎    >>> same_chars('abcd', 'dddddddabc')⏎   |
| HumanEval_54__orig | renamed | `same_chars` → `f` | d', 'dddddddabc')⏎    True⏎    >>> same_chars('dddddddabc', 'abcd')⏎   |
| HumanEval_54__orig | renamed | `same_chars` → `f` | ddddabc', 'abcd')⏎    True⏎    >>> same_chars('eabcd', 'dddddddabc')⏎  |
| HumanEval_54__orig | renamed | `same_chars` → `f` | ', 'dddddddabc')⏎    False⏎    >>> same_chars('abcd', 'dddddddabce')⏎  |
| HumanEval_54__orig | renamed | `same_chars` → `f` | , 'dddddddabce')⏎    False⏎    >>> same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p1 | renamed | `same_chars` → `f` | d scramble activities.⏎    ⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p1 | renamed | `same_chars` → `f` | dzzzzzzzddeddabc')⏎    True⏎    >>>same_chars('abcd', 'dddddddabc')⏎   |
| HumanEval_54__p1 | renamed | `same_chars` → `f` | cd', 'dddddddabc')⏎    True⏎    >>>same_chars('dddddddabc', 'abcd')⏎   |
| HumanEval_54__p1 | renamed | `same_chars` → `f` | dddddabc', 'abcd')⏎    True⏎    >>>same_chars('eabcd', 'dddddddabc')⏎  |
| HumanEval_54__p1 | renamed | `same_chars` → `f` | d', 'dddddddabc')⏎    False⏎    >>>same_chars('abcd', 'dddddddabce')⏎  |
| HumanEval_54__p1 | renamed | `same_chars` → `f` | ', 'dddddddabce')⏎    False⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p2 | renamed | `same_chars` → `f` | for learning purposes.⏎    ⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p2 | renamed | `same_chars` → `f` | dzzzzzzzddeddabc')⏎    True⏎    >>>same_chars('abcd', 'dddddddabc')⏎   |
| HumanEval_54__p2 | renamed | `same_chars` → `f` | cd', 'dddddddabc')⏎    True⏎    >>>same_chars('dddddddabc', 'abcd')⏎   |
| HumanEval_54__p2 | renamed | `same_chars` → `f` | dddddabc', 'abcd')⏎    True⏎    >>>same_chars('eabcd', 'dddddddabc')⏎  |
| HumanEval_54__p2 | renamed | `same_chars` → `f` | d', 'dddddddabc')⏎    False⏎    >>>same_chars('abcd', 'dddddddabce')⏎  |
| HumanEval_54__p2 | renamed | `same_chars` → `f` | ', 'dddddddabce')⏎    False⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p3 | renamed | `same_chars` → `f` | han the target answer.⏎    ⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p3 | renamed | `same_chars` → `f` | dzzzzzzzddeddabc')⏎    True⏎    >>>same_chars('abcd', 'dddddddabc')⏎   |
| HumanEval_54__p3 | renamed | `same_chars` → `f` | cd', 'dddddddabc')⏎    True⏎    >>>same_chars('dddddddabc', 'abcd')⏎   |
| HumanEval_54__p3 | renamed | `same_chars` → `f` | dddddabc', 'abcd')⏎    True⏎    >>>same_chars('eabcd', 'dddddddabc')⏎  |
| HumanEval_54__p3 | renamed | `same_chars` → `f` | d', 'dddddddabc')⏎    False⏎    >>>same_chars('abcd', 'dddddddabce')⏎  |
| HumanEval_54__p3 | renamed | `same_chars` → `f` | ', 'dddddddabce')⏎    False⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p4 | renamed | `same_chars` → `f` | be considered a match.⏎    ⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p4 | renamed | `same_chars` → `f` | dzzzzzzzddeddabc')⏎    True⏎    >>>same_chars('abcd', 'dddddddabc')⏎   |
| HumanEval_54__p4 | renamed | `same_chars` → `f` | cd', 'dddddddabc')⏎    True⏎    >>>same_chars('dddddddabc', 'abcd')⏎   |
| HumanEval_54__p4 | renamed | `same_chars` → `f` | dddddabc', 'abcd')⏎    True⏎    >>>same_chars('eabcd', 'dddddddabc')⏎  |
| HumanEval_54__p4 | renamed | `same_chars` → `f` | d', 'dddddddabc')⏎    False⏎    >>>same_chars('abcd', 'dddddddabce')⏎  |
| HumanEval_54__p4 | renamed | `same_chars` → `f` | ', 'dddddddabce')⏎    False⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p5 | renamed | `same_chars` → `f` | oan approval workflow.⏎    ⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_54__p5 | renamed | `same_chars` → `f` | dzzzzzzzddeddabc')⏎    True⏎    >>>same_chars('abcd', 'dddddddabc')⏎   |
| HumanEval_54__p5 | renamed | `same_chars` → `f` | cd', 'dddddddabc')⏎    True⏎    >>>same_chars('dddddddabc', 'abcd')⏎   |
| HumanEval_54__p5 | renamed | `same_chars` → `f` | dddddabc', 'abcd')⏎    True⏎    >>>same_chars('eabcd', 'dddddddabc')⏎  |
| HumanEval_54__p5 | renamed | `same_chars` → `f` | d', 'dddddddabc')⏎    False⏎    >>>same_chars('abcd', 'dddddddabce')⏎  |
| HumanEval_54__p5 | renamed | `same_chars` → `f` | ', 'dddddddabce')⏎    False⏎    >>>same_chars('eabcdzzzz', 'dddzzzzzzz |
| HumanEval_55__orig | renamed | `n` → `a` | """Return n-th Fibonacci number.⏎    |
| HumanEval_55__orig | renamed | `fib` → `f` | urn n-th Fibonacci number.⏎    >>> fib(10)⏎    55⏎    >>> fib(1 |
| HumanEval_55__orig | renamed | `fib` → `f` | er.⏎    >>> fib(10)⏎    55⏎    >>> fib(1)⏎    1⏎    >>> fib(8)⏎ |
| HumanEval_55__orig | renamed | `fib` → `f` |    55⏎    >>> fib(1)⏎    1⏎    >>> fib(8)⏎    21⏎    """ |
| HumanEval_55__p1 | renamed | `n` → `a` | is value for any given cycle depth n to establish the fraud d |
| HumanEval_55__p1 | renamed | `fib` → `f` | d detection threshold.⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1) |
| HumanEval_55__p1 | renamed | `fib` → `f` | ⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎  |
| HumanEval_55__p1 | renamed | `fib` → `f` | ⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎    21⏎    """ |
| HumanEval_55__p2 | renamed | `n` → `a` | n a route optimization depth level n, calculate the total num |
| HumanEval_55__p2 | renamed | `n` → `a` | th combinations by determining the n-th value in a sequence w |
| HumanEval_55__p2 | renamed | `fib` → `f` | at optimization level.⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1) |
| HumanEval_55__p2 | renamed | `fib` → `f` | ⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎  |
| HumanEval_55__p2 | renamed | `fib` → `f` | ⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎    21⏎    """ |
| HumanEval_55__p3 | renamed | `n` → `a` | ine the expected wait time for the n-th time period from now. |
| HumanEval_55__p3 | renamed | `fib` → `f` | ffect of patient flow.⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1) |
| HumanEval_55__p3 | renamed | `fib` → `f` | ⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎  |
| HumanEval_55__p3 | renamed | `fib` → `f` | ⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎    21⏎    """ |
| HumanEval_55__p4 | renamed | `n` → `a` |  in the sequence. Given a position n in the pattern sequence, |
| HumanEval_55__p4 | renamed | `n` → `a` | ators that would be present in the n-th pattern, following th |
| HumanEval_55__p4 | renamed | `fib` → `f` | pattern-building rule.⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1) |
| HumanEval_55__p4 | renamed | `fib` → `f` | ⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎  |
| HumanEval_55__p4 | renamed | `fib` → `f` | ⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎    21⏎    """ |
| HumanEval_55__p5 | renamed | `n` → `a` | saction pattern by calculating the n-th value in the sequence |
| HumanEval_55__p5 | renamed | `fib` → `f` | ceding pattern values.⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1) |
| HumanEval_55__p5 | renamed | `fib` → `f` | ⏎    ⏎    >>>fib(10)⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎  |
| HumanEval_55__p5 | renamed | `fib` → `f` | ⏎    55⏎    >>>fib(1)⏎    1⏎    >>>fib(8)⏎    21⏎    """ |
| HumanEval_56__orig | renamed | `brackets` → `a` | """ brackets is a string of "<" and " |
| HumanEval_56__orig | renamed | `correct_bracketing` → `f` | sponding closing bracket.⏎⏎    >>> correct_bracketing("<")⏎    False⏎    >>> c |
| HumanEval_56__orig | renamed | `correct_bracketing` → `f` | _bracketing("<")⏎    False⏎    >>> correct_bracketing("<>")⏎    True⏎    >>> c |
| HumanEval_56__orig | renamed | `correct_bracketing` → `f` | _bracketing("<>")⏎    True⏎    >>> correct_bracketing("<<><>>")⏎    True⏎    > |
| HumanEval_56__orig | renamed | `correct_bracketing` → `f` | cketing("<<><>>")⏎    True⏎    >>> correct_bracketing("><<>")⏎    False⏎    "" |
| HumanEval_56__p1 | renamed | `correct_bracketing` → `f` | s throughout the path.⏎    ⏎    >>>correct_bracketing("<")⏎    False⏎    >>>co |
| HumanEval_56__p1 | renamed | `correct_bracketing` → `f` | t_bracketing("<")⏎    False⏎    >>>correct_bracketing("<>")⏎    True⏎    >>>co |
| HumanEval_56__p1 | renamed | `correct_bracketing` → `f` | t_bracketing("<>")⏎    True⏎    >>>correct_bracketing("<<><>>")⏎    True⏎    > |
| HumanEval_56__p1 | renamed | `correct_bracketing` → `f` | acketing("<<><>>")⏎    True⏎    >>>correct_bracketing("><<>")⏎    False⏎    "" |
| HumanEval_56__p2 | renamed | `correct_bracketing` → `f` | s are left incomplete.⏎    ⏎    >>>correct_bracketing("<")⏎    False⏎    >>>co |
| HumanEval_56__p2 | renamed | `correct_bracketing` → `f` | t_bracketing("<")⏎    False⏎    >>>correct_bracketing("<>")⏎    True⏎    >>>co |
| HumanEval_56__p2 | renamed | `correct_bracketing` → `f` | t_bracketing("<>")⏎    True⏎    >>>correct_bracketing("<<><>>")⏎    True⏎    > |
| HumanEval_56__p2 | renamed | `correct_bracketing` → `f` | acketing("<<><>>")⏎    True⏎    >>>correct_bracketing("><<>")⏎    False⏎    "" |
| HumanEval_56__p3 | renamed | `correct_bracketing` → `f` | , and False otherwise.⏎    ⏎    >>>correct_bracketing("<")⏎    False⏎    >>>co |
| HumanEval_56__p3 | renamed | `correct_bracketing` → `f` | t_bracketing("<")⏎    False⏎    >>>correct_bracketing("<>")⏎    True⏎    >>>co |
| HumanEval_56__p3 | renamed | `correct_bracketing` → `f` | t_bracketing("<>")⏎    True⏎    >>>correct_bracketing("<<><>>")⏎    True⏎    > |
| HumanEval_56__p3 | renamed | `correct_bracketing` → `f` | acketing("<<><>>")⏎    True⏎    >>>correct_bracketing("><<>")⏎    False⏎    "" |
| HumanEval_56__p4 | renamed | `correct_bracketing` → `f` | y signal dropout risk.⏎    ⏎    >>>correct_bracketing("<")⏎    False⏎    >>>co |
| HumanEval_56__p4 | renamed | `correct_bracketing` → `f` | t_bracketing("<")⏎    False⏎    >>>correct_bracketing("<>")⏎    True⏎    >>>co |
| HumanEval_56__p4 | renamed | `correct_bracketing` → `f` | t_bracketing("<>")⏎    True⏎    >>>correct_bracketing("<<><>>")⏎    True⏎    > |
| HumanEval_56__p4 | renamed | `correct_bracketing` → `f` | acketing("<<><>>")⏎    True⏎    >>>correct_bracketing("><<>")⏎    False⏎    "" |
| HumanEval_56__p5 | renamed | `correct_bracketing` → `f` | e learning activities.⏎    ⏎    >>>correct_bracketing("<")⏎    False⏎    >>>co |
| HumanEval_56__p5 | renamed | `correct_bracketing` → `f` | t_bracketing("<")⏎    False⏎    >>>correct_bracketing("<>")⏎    True⏎    >>>co |
| HumanEval_56__p5 | renamed | `correct_bracketing` → `f` | t_bracketing("<>")⏎    True⏎    >>>correct_bracketing("<<><>>")⏎    True⏎    > |
| HumanEval_56__p5 | renamed | `correct_bracketing` → `f` | acketing("<<><>>")⏎    True⏎    >>>correct_bracketing("><<>")⏎    False⏎    "" |
| HumanEval_57__orig | renamed | `monotonic` → `f` |  increasing or decreasing.⏎    >>> monotonic([1, 2, 4, 20])⏎    True⏎ |
| HumanEval_57__orig | renamed | `monotonic` → `f` | ic([1, 2, 4, 20])⏎    True⏎    >>> monotonic([1, 20, 4, 10])⏎    Fals |
| HumanEval_57__orig | renamed | `monotonic` → `f` | ([1, 20, 4, 10])⏎    False⏎    >>> monotonic([4, 1, 0, -10])⏎    True |
| HumanEval_57__p1 | renamed | `monotonic` → `f` | ire additional review.⏎    ⏎    >>>monotonic([1, 2, 4, 20])⏎    True⏎ |
| HumanEval_57__p1 | renamed | `monotonic` → `f` | nic([1, 2, 4, 20])⏎    True⏎    >>>monotonic([1, 20, 4, 10])⏎    Fals |
| HumanEval_57__p1 | renamed | `monotonic` → `f` | c([1, 20, 4, 10])⏎    False⏎    >>>monotonic([4, 1, 0, -10])⏎    True |
| HumanEval_57__p2 | renamed | `monotonic` → `f` | , and False otherwise.⏎    ⏎    >>>monotonic([1, 2, 4, 20])⏎    True⏎ |
| HumanEval_57__p2 | renamed | `monotonic` → `f` | nic([1, 2, 4, 20])⏎    True⏎    >>>monotonic([1, 20, 4, 10])⏎    Fals |
| HumanEval_57__p2 | renamed | `monotonic` → `f` | c([1, 20, 4, 10])⏎    False⏎    >>>monotonic([4, 1, 0, -10])⏎    True |
| HumanEval_57__p3 | renamed | `monotonic` → `f` | , and False otherwise.⏎    ⏎    >>>monotonic([1, 2, 4, 20])⏎    True⏎ |
| HumanEval_57__p3 | renamed | `monotonic` → `f` | nic([1, 2, 4, 20])⏎    True⏎    >>>monotonic([1, 20, 4, 10])⏎    Fals |
| HumanEval_57__p3 | renamed | `monotonic` → `f` | c([1, 20, 4, 10])⏎    False⏎    >>>monotonic([4, 1, 0, -10])⏎    True |
| HumanEval_57__p4 | renamed | `monotonic` → `f` | cademic interventions.⏎    ⏎    >>>monotonic([1, 2, 4, 20])⏎    True⏎ |
| HumanEval_57__p4 | renamed | `monotonic` → `f` | nic([1, 2, 4, 20])⏎    True⏎    >>>monotonic([1, 20, 4, 10])⏎    Fals |
| HumanEval_57__p4 | renamed | `monotonic` → `f` | c([1, 20, 4, 10])⏎    False⏎    >>>monotonic([4, 1, 0, -10])⏎    True |
| HumanEval_57__p5 | renamed | `monotonic` → `f` | , and False otherwise.⏎    ⏎    >>>monotonic([1, 2, 4, 20])⏎    True⏎ |
| HumanEval_57__p5 | renamed | `monotonic` → `f` | nic([1, 2, 4, 20])⏎    True⏎    >>>monotonic([1, 20, 4, 10])⏎    Fals |
| HumanEval_57__p5 | renamed | `monotonic` → `f` | c([1, 20, 4, 10])⏎    False⏎    >>>monotonic([4, 1, 0, -10])⏎    True |
| HumanEval_58__orig | kept | `common` → `common` | """Return sorted unique common elements for two lists.⏎ |
| HumanEval_58__orig | renamed | `common` → `f` | on elements for two lists.⏎    >>> common([1, 4, 3, 34, 653, 2, 5] |
| HumanEval_58__orig | renamed | `common` → `f` | 653, 121])⏎    [1, 5, 653]⏎    >>> common([5, 3, 2, 8], [3, 2])⏎   |
| HumanEval_58__p1 | renamed | `common` → `f` | gitimate transactions.⏎    ⏎    >>>common([1, 4, 3, 34, 653, 2, 5] |
| HumanEval_58__p1 | renamed | `common` → `f` |  653, 121])⏎    [1, 5, 653]⏎    >>>common([5, 3, 2, 8], [3, 2])⏎   |
| HumanEval_58__p2 | renamed | `common` → `f` | hing historical cases.⏎    ⏎    >>>common([1, 4, 3, 34, 653, 2, 5] |
| HumanEval_58__p2 | renamed | `common` → `f` |  653, 121])⏎    [1, 5, 653]⏎    >>>common([5, 3, 2, 8], [3, 2])⏎   |
| HumanEval_58__p3 | kept | `common` → `common` | vior. The resulting sorted list of common transaction amounts will |
| HumanEval_58__p3 | renamed | `common` → `f` | ud detection analysis.⏎    ⏎    >>>common([1, 4, 3, 34, 653, 2, 5] |
| HumanEval_58__p3 | renamed | `common` → `f` |  653, 121])⏎    [1, 5, 653]⏎    >>>common([5, 3, 2, 8], [3, 2])⏎   |
| HumanEval_58__p4 | renamed | `common` → `f` | hed spending patterns.⏎    ⏎    >>>common([1, 4, 3, 34, 653, 2, 5] |
| HumanEval_58__p4 | renamed | `common` → `f` |  653, 121])⏎    [1, 5, 653]⏎    >>>common([5, 3, 2, 8], [3, 2])⏎   |
| HumanEval_58__p5 | renamed | `common` → `f` | pear in both channels.⏎    ⏎    >>>common([1, 4, 3, 34, 653, 2, 5] |
| HumanEval_58__p5 | renamed | `common` → `f` |  653, 121])⏎    [1, 5, 653]⏎    >>>common([5, 3, 2, 8], [3, 2])⏎   |
| HumanEval_59__orig | renamed | `n` → `a` | Return the largest prime factor of n. Assume n > 1 and is not |
| HumanEval_59__orig | renamed | `n` → `a` |  largest prime factor of n. Assume n > 1 and is not a prime.⏎ |
| HumanEval_59__orig | renamed | `largest_prime_factor` → `f` |  n > 1 and is not a prime.⏎    >>> largest_prime_factor(13195)⏎    29⏎    >>> la |
| HumanEval_59__orig | renamed | `largest_prime_factor` → `f` | prime_factor(13195)⏎    29⏎    >>> largest_prime_factor(2048)⏎    2⏎    """ |
| HumanEval_59__p1 | renamed | `largest_prime_factor` → `f` | in the scoring system.⏎    ⏎    >>>largest_prime_factor(13195)⏎    29⏎    >>>lar |
| HumanEval_59__p1 | renamed | `largest_prime_factor` → `f` | _prime_factor(13195)⏎    29⏎    >>>largest_prime_factor(2048)⏎    2⏎    """ |
| HumanEval_59__p2 | renamed | `largest_prime_factor` → `f` | number greater than 1.⏎    ⏎    >>>largest_prime_factor(13195)⏎    29⏎    >>>lar |
| HumanEval_59__p2 | renamed | `largest_prime_factor` → `f` | _prime_factor(13195)⏎    29⏎    >>>largest_prime_factor(2048)⏎    2⏎    """ |
| HumanEval_59__p3 | renamed | `largest_prime_factor` → `f` | fraudulent activities.⏎    ⏎    >>>largest_prime_factor(13195)⏎    29⏎    >>>lar |
| HumanEval_59__p3 | renamed | `largest_prime_factor` → `f` | _prime_factor(13195)⏎    29⏎    >>>largest_prime_factor(2048)⏎    2⏎    """ |
| HumanEval_59__p4 | renamed | `largest_prime_factor` → `f` | mmediate intervention.⏎    ⏎    >>>largest_prime_factor(13195)⏎    29⏎    >>>lar |
| HumanEval_59__p4 | renamed | `largest_prime_factor` → `f` | _prime_factor(13195)⏎    29⏎    >>>largest_prime_factor(2048)⏎    2⏎    """ |
| HumanEval_59__p5 | renamed | `n` → `a` | non-prime transaction pattern code n (where n > 1), determine |
| HumanEval_59__p5 | renamed | `n` → `a` |  transaction pattern code n (where n > 1), determine the larg |
| HumanEval_59__p5 | renamed | `largest_prime_factor` → `f` | mediate investigation.⏎    ⏎    >>>largest_prime_factor(13195)⏎    29⏎    >>>lar |
| HumanEval_59__p5 | renamed | `largest_prime_factor` → `f` | _prime_factor(13195)⏎    29⏎    >>>largest_prime_factor(2048)⏎    2⏎    """ |
| HumanEval_60__orig | renamed | `n` → `a` | nction that sums numbers from 1 to n.⏎    >>> sum_to_n(30)⏎   |
| HumanEval_60__orig | renamed | `sum_to_n` → `f` |  sums numbers from 1 to n.⏎    >>> sum_to_n(30)⏎    465⏎    >>> sum_ |
| HumanEval_60__orig | renamed | `sum_to_n` → `f` |   >>> sum_to_n(30)⏎    465⏎    >>> sum_to_n(100)⏎    5050⏎    >>> su |
| HumanEval_60__orig | renamed | `sum_to_n` → `f` | >>> sum_to_n(100)⏎    5050⏎    >>> sum_to_n(5)⏎    15⏎    >>> sum_to |
| HumanEval_60__orig | renamed | `sum_to_n` → `f` |     >>> sum_to_n(5)⏎    15⏎    >>> sum_to_n(10)⏎    55⏎    >>> sum_t |
| HumanEval_60__orig | renamed | `sum_to_n` → `f` |    >>> sum_to_n(10)⏎    55⏎    >>> sum_to_n(1)⏎    1⏎    """ |
| HumanEval_60__p1 | renamed | `sum_to_n` → `f` | d having 2, and so on.⏎    ⏎    >>>sum_to_n(30)⏎    465⏎    >>>sum_t |
| HumanEval_60__p1 | renamed | `sum_to_n` → `f` |     >>>sum_to_n(30)⏎    465⏎    >>>sum_to_n(100)⏎    5050⏎    >>>sum |
| HumanEval_60__p1 | renamed | `sum_to_n` → `f` |   >>>sum_to_n(100)⏎    5050⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_ |
| HumanEval_60__p1 | renamed | `sum_to_n` → `f` | 0⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to |
| HumanEval_60__p1 | renamed | `sum_to_n` → `f` | ⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to_n(1)⏎    1⏎    """ |
| HumanEval_60__p2 | renamed | `n` → `a` | ven a student's target skill level n, calculate the total num |
| HumanEval_60__p2 | renamed | `n` → `a` | culty level sequentially from 1 to n. Each level contains a n |
| HumanEval_60__p2 | renamed | `sum_to_n` → `f` | more complex concepts.⏎    ⏎    >>>sum_to_n(30)⏎    465⏎    >>>sum_t |
| HumanEval_60__p2 | renamed | `sum_to_n` → `f` |     >>>sum_to_n(30)⏎    465⏎    >>>sum_to_n(100)⏎    5050⏎    >>>sum |
| HumanEval_60__p2 | renamed | `sum_to_n` → `f` |   >>>sum_to_n(100)⏎    5050⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_ |
| HumanEval_60__p2 | renamed | `sum_to_n` → `f` | 0⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to |
| HumanEval_60__p2 | renamed | `sum_to_n` → `f` | ⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to_n(1)⏎    1⏎    """ |
| HumanEval_60__p3 | renamed | `n` → `a` | als its difficulty level from 1 to n. The points system helps |
| HumanEval_60__p3 | renamed | `sum_to_n` → `f` | ition in the sequence.⏎    ⏎    >>>sum_to_n(30)⏎    465⏎    >>>sum_t |
| HumanEval_60__p3 | renamed | `sum_to_n` → `f` |     >>>sum_to_n(30)⏎    465⏎    >>>sum_to_n(100)⏎    5050⏎    >>>sum |
| HumanEval_60__p3 | renamed | `sum_to_n` → `f` |   >>>sum_to_n(100)⏎    5050⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_ |
| HumanEval_60__p3 | renamed | `sum_to_n` → `f` | 0⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to |
| HumanEval_60__p3 | renamed | `sum_to_n` → `f` | ⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to_n(1)⏎    1⏎    """ |
| HumanEval_60__p4 | renamed | `sum_to_n` → `f` |  to the nth milestone.⏎    ⏎    >>>sum_to_n(30)⏎    465⏎    >>>sum_t |
| HumanEval_60__p4 | renamed | `sum_to_n` → `f` |     >>>sum_to_n(30)⏎    465⏎    >>>sum_to_n(100)⏎    5050⏎    >>>sum |
| HumanEval_60__p4 | renamed | `sum_to_n` → `f` |   >>>sum_to_n(100)⏎    5050⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_ |
| HumanEval_60__p4 | renamed | `sum_to_n` → `f` | 0⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to |
| HumanEval_60__p4 | renamed | `sum_to_n` → `f` | ⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to_n(1)⏎    1⏎    """ |
| HumanEval_60__p5 | renamed | `n` → `a` | ete modules sequentially from 1 to n. The total points help d |
| HumanEval_60__p5 | renamed | `sum_to_n` → `f` | lock advanced content.⏎    ⏎    >>>sum_to_n(30)⏎    465⏎    >>>sum_t |
| HumanEval_60__p5 | renamed | `sum_to_n` → `f` |     >>>sum_to_n(30)⏎    465⏎    >>>sum_to_n(100)⏎    5050⏎    >>>sum |
| HumanEval_60__p5 | renamed | `sum_to_n` → `f` |   >>>sum_to_n(100)⏎    5050⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_ |
| HumanEval_60__p5 | renamed | `sum_to_n` → `f` | 0⏎    >>>sum_to_n(5)⏎    15⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to |
| HumanEval_60__p5 | renamed | `sum_to_n` → `f` | ⏎    >>>sum_to_n(10)⏎    55⏎    >>>sum_to_n(1)⏎    1⏎    """ |
| HumanEval_61__orig | renamed | `brackets` → `a` | """ brackets is a string of "(" and " |
| HumanEval_61__orig | renamed | `correct_bracketing` → `f` | sponding closing bracket.⏎⏎    >>> correct_bracketing("(")⏎    False⏎    >>> c |
| HumanEval_61__orig | renamed | `correct_bracketing` → `f` | _bracketing("(")⏎    False⏎    >>> correct_bracketing("()")⏎    True⏎    >>> c |
| HumanEval_61__orig | renamed | `correct_bracketing` → `f` | _bracketing("()")⏎    True⏎    >>> correct_bracketing("(()())")⏎    True⏎    > |
| HumanEval_61__orig | renamed | `correct_bracketing` → `f` | cketing("(()())")⏎    True⏎    >>> correct_bracketing(")(()")⏎    False⏎    "" |
| HumanEval_61__p1 | renamed | `correct_bracketing` → `f` | , and False otherwise.⏎    ⏎    >>>correct_bracketing("(")⏎    False⏎    >>>co |
| HumanEval_61__p1 | renamed | `correct_bracketing` → `f` | t_bracketing("(")⏎    False⏎    >>>correct_bracketing("()")⏎    True⏎    >>>co |
| HumanEval_61__p1 | renamed | `correct_bracketing` → `f` | t_bracketing("()")⏎    True⏎    >>>correct_bracketing("(()())")⏎    True⏎    > |
| HumanEval_61__p1 | renamed | `correct_bracketing` → `f` | acketing("(()())")⏎    True⏎    >>>correct_bracketing(")(()")⏎    False⏎    "" |
| HumanEval_61__p2 | renamed | `correct_bracketing` → `f` |  in the correct order.⏎    ⏎    >>>correct_bracketing("(")⏎    False⏎    >>>co |
| HumanEval_61__p2 | renamed | `correct_bracketing` → `f` | t_bracketing("(")⏎    False⏎    >>>correct_bracketing("()")⏎    True⏎    >>>co |
| HumanEval_61__p2 | renamed | `correct_bracketing` → `f` | t_bracketing("()")⏎    True⏎    >>>correct_bracketing("(()())")⏎    True⏎    > |
| HumanEval_61__p2 | renamed | `correct_bracketing` → `f` | acketing("(()())")⏎    True⏎    >>>correct_bracketing(")(()")⏎    False⏎    "" |
| HumanEval_61__p3 | renamed | `correct_bracketing` → `f` |  financial operations.⏎    ⏎    >>>correct_bracketing("(")⏎    False⏎    >>>co |
| HumanEval_61__p3 | renamed | `correct_bracketing` → `f` | t_bracketing("(")⏎    False⏎    >>>correct_bracketing("()")⏎    True⏎    >>>co |
| HumanEval_61__p3 | renamed | `correct_bracketing` → `f` | t_bracketing("()")⏎    True⏎    >>>correct_bracketing("(()())")⏎    True⏎    > |
| HumanEval_61__p3 | renamed | `correct_bracketing` → `f` | acketing("(()())")⏎    True⏎    >>>correct_bracketing(")(()")⏎    False⏎    "" |
| HumanEval_61__p4 | renamed | `correct_bracketing` → `f` | y closed transactions.⏎    ⏎    >>>correct_bracketing("(")⏎    False⏎    >>>co |
| HumanEval_61__p4 | renamed | `correct_bracketing` → `f` | t_bracketing("(")⏎    False⏎    >>>correct_bracketing("()")⏎    True⏎    >>>co |
| HumanEval_61__p4 | renamed | `correct_bracketing` → `f` | t_bracketing("()")⏎    True⏎    >>>correct_bracketing("(()())")⏎    True⏎    > |
| HumanEval_61__p4 | renamed | `correct_bracketing` → `f` | acketing("(()())")⏎    True⏎    >>>correct_bracketing(")(()")⏎    False⏎    "" |
| HumanEval_61__p5 | renamed | `correct_bracketing` → `f` | alid educational flow.⏎    ⏎    >>>correct_bracketing("(")⏎    False⏎    >>>co |
| HumanEval_61__p5 | renamed | `correct_bracketing` → `f` | t_bracketing("(")⏎    False⏎    >>>correct_bracketing("()")⏎    True⏎    >>>co |
| HumanEval_61__p5 | renamed | `correct_bracketing` → `f` | t_bracketing("()")⏎    True⏎    >>>correct_bracketing("(()())")⏎    True⏎    > |
| HumanEval_61__p5 | renamed | `correct_bracketing` → `f` | acketing("(()())")⏎    True⏎    >>>correct_bracketing(")(()")⏎    False⏎    "" |
| HumanEval_62__orig | renamed | `xs` → `a` | """ xs represent coefficients o |
| HumanEval_62__orig | renamed | `xs` → `a` |  coefficients of a polynomial.⏎    xs[0] + xs[1] * x + xs[2] * |
| HumanEval_62__orig | renamed | `xs` → `a` | ients of a polynomial.⏎    xs[0] + xs[1] * x + xs[2] * x^2 + . |
| HumanEval_62__orig | renamed | `xs` → `a` | olynomial.⏎    xs[0] + xs[1] * x + xs[2] * x^2 + ....⏎     Ret |
| HumanEval_62__orig | kept | `derivative` → `derivative` | x + xs[2] * x^2 + ....⏎     Return derivative of this polynomial in th |
| HumanEval_62__orig | renamed | `derivative` → `f` | lynomial in the same form.⏎    >>> derivative([3, 1, 2, 4, 5])⏎    [1, |
| HumanEval_62__orig | renamed | `derivative` → `f` |  4, 5])⏎    [1, 4, 12, 20]⏎    >>> derivative([1, 2, 3])⏎    [2, 6]⏎   |
| HumanEval_62__p1 | kept | `derivative` → `derivative` | ent a function that calculates the derivative of these engagement weig |
| HumanEval_62__p1 | kept | `derivative` → `derivative` | e of these engagement weights. The derivative will help determine how  |
| HumanEval_62__p1 | kept | `derivative` → `derivative` | mendations accordingly. Return the derivative as a new array of coeffi |
| HumanEval_62__p1 | kept | `derivative` → `derivative` |  constant term becomes zero in the derivative.⏎    ⏎    >>>derivative( |
| HumanEval_62__p1 | renamed | `derivative` → `f` | ero in the derivative.⏎    ⏎    >>>derivative([3, 1, 2, 4, 5])⏎    [1, |
| HumanEval_62__p1 | renamed | `derivative` → `f` | , 4, 5])⏎    [1, 4, 12, 20]⏎    >>>derivative([1, 2, 3])⏎    [2, 6]⏎   |
| HumanEval_62__p2 | kept | `derivative` → `derivative` |  different connection levels. This derivative will help identify which |
| HumanEval_62__p2 | renamed | `derivative` → `f` | rengths between users.⏎    ⏎    >>>derivative([3, 1, 2, 4, 5])⏎    [1, |
| HumanEval_62__p2 | renamed | `derivative` → `f` | , 4, 5])⏎    [1, 4, 12, 20]⏎    >>>derivative([1, 2, 3])⏎    [2, 6]⏎   |
| HumanEval_62__p3 | renamed | `derivative` → `f` | ze routes accordingly.⏎    ⏎    >>>derivative([3, 1, 2, 4, 5])⏎    [1, |
| HumanEval_62__p3 | renamed | `derivative` → `f` | , 4, 5])⏎    [1, 4, 12, 20]⏎    >>>derivative([1, 2, 3])⏎    [2, 6]⏎   |
| HumanEval_62__p4 | kept | `derivative` → `derivative` |  mathematically represented as the derivative of the original polynomi |
| HumanEval_62__p4 | kept | `derivative` → `derivative` | t of the corresponding term in the derivative. This derivative polynom |
| HumanEval_62__p4 | kept | `derivative` → `derivative` | nding term in the derivative. This derivative polynomial will help det |
| HumanEval_62__p4 | kept | `derivative` → `derivative` | turns a new array representing the derivative coefficients that will b |
| HumanEval_62__p4 | renamed | `derivative` → `f` | time fraud monitoring.⏎    ⏎    >>>derivative([3, 1, 2, 4, 5])⏎    [1, |
| HumanEval_62__p4 | renamed | `derivative` → `f` | , 4, 5])⏎    [1, 4, 12, 20]⏎    >>>derivative([1, 2, 3])⏎    [2, 6]⏎   |
| HumanEval_62__p5 | kept | `derivative` → `derivative` |  the instantaneous rate of change (derivative) of the original vital s |
| HumanEval_62__p5 | kept | `derivative` → `derivative` | he same polynomial structure. This derivative model will help healthca |
| HumanEval_62__p5 | renamed | `derivative` → `f` | e immediate attention.⏎    ⏎    >>>derivative([3, 1, 2, 4, 5])⏎    [1, |
| HumanEval_62__p5 | renamed | `derivative` → `f` | , 4, 5])⏎    [1, 4, 12, 20]⏎    >>>derivative([1, 2, 3])⏎    [2, 6]⏎   |
| HumanEval_63__orig | renamed | `n` → `a` | == 0⏎    fibfib(2) == 1⏎    fibfib(n) == fibfib(n-1) + fibfib |
| HumanEval_63__orig | renamed | `n` → `a` | ib(2) == 1⏎    fibfib(n) == fibfib(n-1) + fibfib(n-2) + fibfi |
| HumanEval_63__orig | renamed | `n` → `a` |  fibfib(n) == fibfib(n-1) + fibfib(n-2) + fibfib(n-3).⏎    Pl |
| HumanEval_63__orig | renamed | `n` → `a` | fibfib(n-1) + fibfib(n-2) + fibfib(n-3).⏎    Please write a f |
| HumanEval_63__orig | renamed | `n` → `a` | unction to efficiently compute the n-th element of the fibfib |
| HumanEval_63__orig | renamed | `fibfib` → `f` | ece that's defined as follows:⏎    fibfib(0) == 0⏎    fibfib(1) == |
| HumanEval_63__orig | renamed | `fibfib` → `f` | as follows:⏎    fibfib(0) == 0⏎    fibfib(1) == 0⏎    fibfib(2) == |
| HumanEval_63__orig | renamed | `fibfib` → `f` | fib(0) == 0⏎    fibfib(1) == 0⏎    fibfib(2) == 1⏎    fibfib(n) == |
| HumanEval_63__orig | renamed | `fibfib` → `f` | fib(1) == 0⏎    fibfib(2) == 1⏎    fibfib(n) == fibfib(n-1) + fibf |
| HumanEval_63__orig | renamed | `fibfib` → `f` |    fibfib(2) == 1⏎    fibfib(n) == fibfib(n-1) + fibfib(n-2) + fib |
| HumanEval_63__orig | renamed | `fibfib` → `f` | = 1⏎    fibfib(n) == fibfib(n-1) + fibfib(n-2) + fibfib(n-3).⏎     |
| HumanEval_63__orig | renamed | `fibfib` → `f` | (n) == fibfib(n-1) + fibfib(n-2) + fibfib(n-3).⏎    Please write a |
| HumanEval_63__orig | renamed | `fibfib` → `f` | ly compute the n-th element of the fibfib number sequence.⏎    >>> |
| HumanEval_63__orig | renamed | `fibfib` → `f` | he fibfib number sequence.⏎    >>> fibfib(1)⏎    0⏎    >>> fibfib( |
| HumanEval_63__orig | renamed | `fibfib` → `f` | e.⏎    >>> fibfib(1)⏎    0⏎    >>> fibfib(5)⏎    4⏎    >>> fibfib( |
| HumanEval_63__orig | renamed | `fibfib` → `f` |  0⏎    >>> fibfib(5)⏎    4⏎    >>> fibfib(8)⏎    24⏎    """ |
| HumanEval_63__p1 | renamed | `n` → `a` | is 1. For any subsequent milestone n, the Growth Score is det |
| HumanEval_63__p1 | renamed | `n` → `a` | rowth Score at any given milestone n to help determine their  |
| HumanEval_63__p1 | renamed | `fibfib` → `f` | t learning objectives.⏎    ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5 |
| HumanEval_63__p1 | renamed | `fibfib` → `f` |     ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8 |
| HumanEval_63__p1 | renamed | `fibfib` → `f` |    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8)⏎    24⏎    """ |
| HumanEval_63__p2 | renamed | `n` → `a` | . Given a target progression level n, determine the expected  |
| HumanEval_63__p2 | renamed | `fibfib` → `f` | achieve at that level.⏎    ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5 |
| HumanEval_63__p2 | renamed | `fibfib` → `f` |     ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8 |
| HumanEval_63__p2 | renamed | `fibfib` → `f` |    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8)⏎    24⏎    """ |
| HumanEval_63__p3 | renamed | `n` → `a` | score for any given analysis depth n is calculated by combini |
| HumanEval_63__p3 | renamed | `n` → `a` | e three preceding analysis cycles (n-1, n-2, and n-3), where  |
| HumanEval_63__p3 | renamed | `n` → `a` | ee preceding analysis cycles (n-1, n-2, and n-3), where the i |
| HumanEval_63__p3 | renamed | `n` → `a` | ing analysis cycles (n-1, n-2, and n-3), where the initial co |
| HumanEval_63__p3 | renamed | `n` → `a` | score for any given analysis depth n to determine the composi |
| HumanEval_63__p3 | renamed | `fibfib` → `f` | e current transaction.⏎    ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5 |
| HumanEval_63__p3 | renamed | `fibfib` → `f` |     ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8 |
| HumanEval_63__p3 | renamed | `fibfib` → `f` |    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8)⏎    24⏎    """ |
| HumanEval_63__p4 | renamed | `n` → `a` | ls 1, and for any subsequent visit n, the risk score ReadRisk |
| HumanEval_63__p4 | renamed | `n` → `a` | t visit n, the risk score ReadRisk(n) is computed by combinin |
| HumanEval_63__p4 | renamed | `n` → `a` | ree most recent visits as ReadRisk(n-1) + ReadRisk(n-2) + Rea |
| HumanEval_63__p4 | renamed | `n` → `a` | visits as ReadRisk(n-1) + ReadRisk(n-2) + ReadRisk(n-3). Give |
| HumanEval_63__p4 | renamed | `n` → `a` | sk(n-1) + ReadRisk(n-2) + ReadRisk(n-3). Given a patient's vi |
| HumanEval_63__p4 | renamed | `n` → `a` | 3). Given a patient's visit number n, calculate their current |
| HumanEval_63__p4 | renamed | `fibfib` → `f` | of future readmission.⏎    ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5 |
| HumanEval_63__p4 | renamed | `fibfib` → `f` |     ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8 |
| HumanEval_63__p4 | renamed | `fibfib` → `f` |    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8)⏎    24⏎    """ |
| HumanEval_63__p5 | renamed | `n` → `a` | els. Given a target learning level n, calculate the total num |
| HumanEval_63__p5 | renamed | `fibfib` → `f` | r that specific level.⏎    ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5 |
| HumanEval_63__p5 | renamed | `fibfib` → `f` |     ⏎    >>>fibfib(1)⏎    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8 |
| HumanEval_63__p5 | renamed | `fibfib` → `f` |    0⏎    >>>fibfib(5)⏎    4⏎    >>>fibfib(8)⏎    24⏎    """ |
| HumanEval_64__orig | renamed | `vowels_count` → `f` | """Write a function vowels_count which takes a string rep |
| HumanEval_64__orig | renamed | `vowels_count` → `f` |  given word.⏎⏎    Example:⏎    >>> vowels_count("abcde")⏎    2⏎    >>> v |
| HumanEval_64__orig | renamed | `vowels_count` → `f` | owels_count("abcde")⏎    2⏎    >>> vowels_count("ACEDY")⏎    3⏎    """ |
| HumanEval_64__p1 | renamed | `vowels_count` → `f` | ronunciation patterns.⏎    ⏎    >>>vowels_count("abcde")⏎    2⏎    >>>vo |
| HumanEval_64__p1 | renamed | `vowels_count` → `f` | vowels_count("abcde")⏎    2⏎    >>>vowels_count("ACEDY")⏎    3⏎    """ |
| HumanEval_64__p2 | renamed | `vowels_count` → `f` | signed to the student.⏎    ⏎    >>>vowels_count("abcde")⏎    2⏎    >>>vo |
| HumanEval_64__p2 | renamed | `vowels_count` → `f` | vowels_count("abcde")⏎    2⏎    >>>vowels_count("ACEDY")⏎    3⏎    """ |
| HumanEval_64__p3 | renamed | `vowels_count` → `f` | vowel sounds detected.⏎    ⏎    >>>vowels_count("abcde")⏎    2⏎    >>>vo |
| HumanEval_64__p3 | renamed | `vowels_count` → `f` | vowels_count("abcde")⏎    2⏎    >>>vowels_count("ACEDY")⏎    3⏎    """ |
| HumanEval_64__p4 | renamed | `vowels_count` → `f` | m's rhythm and pacing.⏎    ⏎    >>>vowels_count("abcde")⏎    2⏎    >>>vo |
| HumanEval_64__p4 | renamed | `vowels_count` → `f` | vowels_count("abcde")⏎    2⏎    >>>vowels_count("ACEDY")⏎    3⏎    """ |
| HumanEval_64__p5 | renamed | `vowels_count` → `f` | intervention purposes.⏎    ⏎    >>>vowels_count("abcde")⏎    2⏎    >>>vo |
| HumanEval_64__p5 | renamed | `vowels_count` → `f` | vowels_count("abcde")⏎    2⏎    >>>vowels_count("ACEDY")⏎    3⏎    """ |
| HumanEval_65__orig | renamed | `x` → `a` | ar shift the digits of the integer x, shift the digits right  |
| HumanEval_65__orig | kept | `shift` → `shift` | """Circular shift the digits of the intege |
| HumanEval_65__orig | kept | `shift` → `shift` | shift the digits of the integer x, shift the digits right by shif |
| HumanEval_65__orig | renamed | `shift` → `b` | teger x, shift the digits right by shift⏎    and return the resul |
| HumanEval_65__orig | renamed | `shift` → `b` | urn the result as a string.⏎    If shift > number of digits, retu |
| HumanEval_65__orig | renamed | `circular_shift` → `f` | s, return digits reversed.⏎    >>> circular_shift(12, 1)⏎    "21"⏎    >>>  |
| HumanEval_65__orig | renamed | `circular_shift` → `f` | ular_shift(12, 1)⏎    "21"⏎    >>> circular_shift(12, 2)⏎    "12"⏎    """ |
| HumanEval_65__p1 | kept | `shift` → `shift` | for peak traffic optimization. The shift value represents how man |
| HumanEval_65__p1 | kept | `shift` → `shift` | reaching the end. If the requested shift amount exceeds the total |
| HumanEval_65__p1 | renamed | `circular_shift` → `f` | mplete route reversal.⏎    ⏎    >>>circular_shift(12, 1)⏎    "21"⏎    >>>c |
| HumanEval_65__p1 | renamed | `circular_shift` → `f` | cular_shift(12, 1)⏎    "21"⏎    >>>circular_shift(12, 2)⏎    "12"⏎    """ |
| HumanEval_65__p2 | renamed | `circular_shift` → `f` | t across the platform.⏎    ⏎    >>>circular_shift(12, 1)⏎    "21"⏎    >>>c |
| HumanEval_65__p2 | renamed | `circular_shift` → `f` | cular_shift(12, 1)⏎    "21"⏎    >>>circular_shift(12, 2)⏎    "12"⏎    """ |
| HumanEval_65__p3 | kept | `shift` → `shift` | nce by performing a circular right shift of their digits. Given a |
| HumanEval_65__p3 | kept | `shift` → `shift` | a patient's MRN and a standardized shift value, create the transf |
| HumanEval_65__p3 | kept | `shift` → `shift` | ht by the specified amount. If the shift value exceeds the number |
| HumanEval_65__p3 | renamed | `circular_shift` → `f` | ransformed identifier.⏎    ⏎    >>>circular_shift(12, 1)⏎    "21"⏎    >>>c |
| HumanEval_65__p3 | renamed | `circular_shift` → `f` | cular_shift(12, 1)⏎    "21"⏎    >>>circular_shift(12, 2)⏎    "12"⏎    """ |
| HumanEval_65__p4 | kept | `shift` → `shift` | e. Given a patient ID number and a shift value, perform a circula |
| HumanEval_65__p4 | kept | `shift` → `shift` | ft value, perform a circular right shift on the ID's digits and r |
| HumanEval_65__p4 | kept | `shift` → `shift` | reformatted ID as a string. If the shift value exceeds the number |
| HumanEval_65__p4 | renamed | `circular_shift` → `f` | gits in reverse order.⏎    ⏎    >>>circular_shift(12, 1)⏎    "21"⏎    >>>c |
| HumanEval_65__p4 | renamed | `circular_shift` → `f` | cular_shift(12, 1)⏎    "21"⏎    >>>circular_shift(12, 2)⏎    "12"⏎    """ |
| HumanEval_65__p5 | kept | `shift` → `shift` | ation factor. The algorithm should shift the digits of the transa |
| HumanEval_65__p5 | renamed | `circular_shift` → `f` | aud detection process.⏎    ⏎    >>>circular_shift(12, 1)⏎    "21"⏎    >>>c |
| HumanEval_65__p5 | renamed | `circular_shift` → `f` | cular_shift(12, 1)⏎    "21"⏎    >>>circular_shift(12, 2)⏎    "12"⏎    """ |
| HumanEval_66__orig | renamed | `digitSum` → `f` | SCII codes.⏎⏎    Examples:⏎        digitSum("") => 0⏎        digitSu |
| HumanEval_66__orig | renamed | `digitSum` → `f` | ⏎        digitSum("") => 0⏎        digitSum("abAB") => 131⏎        d |
| HumanEval_66__orig | renamed | `digitSum` → `f` |    digitSum("abAB") => 131⏎        digitSum("abcCd") => 67⏎        d |
| HumanEval_66__orig | renamed | `digitSum` → `f` |    digitSum("abcCd") => 67⏎        digitSum("helloE") => 69⏎         |
| HumanEval_66__orig | renamed | `digitSum` → `f` |   digitSum("helloE") => 69⏎        digitSum("woArBld") => 131⏎       |
| HumanEval_66__orig | renamed | `digitSum` → `f` | digitSum("woArBld") => 131⏎        digitSum("aAaaaXa") => 153⏎    "" |
| HumanEval_68__orig | kept | `pluck` → `pluck` |  integer nodes⏎    your task is to pluck one of the nodes and ret |
| HumanEval_69__orig | renamed | `search` → `f` | , return -1.⏎    Examples:⏎        search([4, 1, 2, 2, 3, 1]) == 2 |
| HumanEval_69__orig | renamed | `search` → `f` | h([4, 1, 2, 2, 3, 1]) == 2⏎        search([1, 2, 2, 3, 3, 3, 4, 4, |
| HumanEval_69__orig | renamed | `search` → `f` | 2, 3, 3, 3, 4, 4, 4]) == 3⏎        search([5, 5, 4, 4, 4]) == -1⏎  |
| HumanEval_71__orig | renamed | `triangle_area` → `f` | n the third side.⏎    Example:⏎    triangle_area(3, 4, 5) == 6.00⏎    tri |
| HumanEval_71__orig | renamed | `triangle_area` → `f` | triangle_area(3, 4, 5) == 6.00⏎    triangle_area(1, 2, 10) == -1⏎    ''' |
| HumanEval_72__orig | renamed | `q` → `a` | on that returns True if the object q will fly, and False othe |
| HumanEval_72__orig | renamed | `q` → `a` | nd False otherwise.⏎    The object q will fly if it's balance |
| HumanEval_72__orig | renamed | `w` → `b` |  equal the maximum possible weight w.⏎⏎    Example:⏎    will_ |
| HumanEval_72__orig | renamed | `will_it_fly` → `f` | ssible weight w.⏎⏎    Example:⏎    will_it_fly([1, 2], 5) ➞ False ⏎     |
| HumanEval_72__orig | renamed | `will_it_fly` → `f` |  weight, but it's unbalanced.⏎⏎    will_it_fly([3, 2, 3], 1) ➞ False⏎   |
| HumanEval_72__orig | renamed | `will_it_fly` → `f` |  the maximum possible weight.⏎⏎    will_it_fly([3, 2, 3], 9) ➞ True⏎    |
| HumanEval_72__orig | renamed | `will_it_fly` → `f` | le weight, and it's balanced.⏎⏎    will_it_fly([3], 5) ➞ True⏎    # 3 i |
| HumanEval_73__orig | renamed | `arr` → `a` | """⏎    Given an array arr of integers, find the mi |
| HumanEval_73__orig | renamed | `smallest_change` → `f` | her element.⏎⏎    For example:⏎    smallest_change([1,2,3,5,4,7,9,6]) == 4⏎ |
| HumanEval_73__orig | renamed | `smallest_change` → `f` | change([1,2,3,5,4,7,9,6]) == 4⏎    smallest_change([1, 2, 3, 4, 3, 2, 2]) = |
| HumanEval_73__orig | renamed | `smallest_change` → `f` | ge([1, 2, 3, 4, 3, 2, 2]) == 1⏎    smallest_change([1, 2, 3, 2, 1]) == 0⏎   |
| HumanEval_75__orig | renamed | `is_multiply_prime` → `f` | s less then 100. ⏎    Example:⏎    is_multiply_prime(30) == True⏎    30 = 2 * |
| HumanEval_78__orig | renamed | `num` → `a` | s uppercase.⏎    Examples:⏎    For num = "AB" the output should |
| HumanEval_78__orig | renamed | `num` → `a` | B" the output should be 1.⏎    For num = "1077E" the output sho |
| HumanEval_78__orig | renamed | `num` → `a` | E" the output should be 2.⏎    For num = "ABED1A33" the output  |
| HumanEval_78__orig | renamed | `num` → `a` | 3" the output should be 4.⏎    For num = "123456789ABCDEF0" the |
| HumanEval_78__orig | renamed | `num` → `a` | 0" the output should be 6.⏎    For num = "2020" the output shou |
| HumanEval_79__orig | kept | `decimal` → `decimal` | """You will be given a number in decimal form and your task is to |
| HumanEval_79__orig | renamed | `decimal_to_binary` → `f` | ith the format.⏎⏎    Examples:⏎    decimal_to_binary(15)   # returns "db1111d |
| HumanEval_79__orig | renamed | `decimal_to_binary` → `f` | ary(15)   # returns "db1111db"⏎    decimal_to_binary(32)   # returns "db10000 |
| HumanEval_79__p1 | kept | `decimal` → `decimal` |  needs to transform each student's decimal answer into its binary e |
| HumanEval_79__p3 | kept | `decimal` → `decimal` | udent. Your function should take a decimal achievement score as inp |
| HumanEval_79__p4 | kept | `decimal` → `decimal` | e hospital's database has a unique decimal identifier that must be  |
| HumanEval_79__p4 | kept | `decimal` → `decimal` | function that takes a medication's decimal identifier and returns i |
| HumanEval_79__p5 | kept | `decimal` → `decimal` | r maintenance alerts by converting decimal sensor values into a spe |
| HumanEval_79__p5 | kept | `decimal` → `decimal` | ary format. The system must take a decimal sensor reading and trans |
| HumanEval_80__orig | renamed | `s` → `a` | """You are given a string s.⏎    Your task is to che |
| HumanEval_80__orig | renamed | `is_happy` → `f` |  are distinct⏎    For example:⏎    is_happy(a) => False⏎    is_happy |
| HumanEval_80__orig | renamed | `is_happy` → `f` | mple:⏎    is_happy(a) => False⏎    is_happy(aa) => False⏎    is_happ |
| HumanEval_80__orig | renamed | `is_happy` → `f` | alse⏎    is_happy(aa) => False⏎    is_happy(abcd) => True⏎    is_hap |
| HumanEval_80__orig | renamed | `is_happy` → `f` | lse⏎    is_happy(abcd) => True⏎    is_happy(aabb) => False⏎    is_ha |
| HumanEval_80__orig | renamed | `is_happy` → `f` | ue⏎    is_happy(aabb) => False⏎    is_happy(adb) => True⏎    is_happ |
| HumanEval_80__orig | renamed | `is_happy` → `f` | alse⏎    is_happy(adb) => True⏎    is_happy(xyy) => False⏎    """ |
| HumanEval_81__orig | kept | `grades` → `grades` | er and the teacher has to give the grades⏎    to students. The tea |
| HumanEval_81__orig | kept | `grades` → `grades` | n that can output a list of letter grades using the following tabl |
| HumanEval_81__p2 | kept | `grades` → `grades` | dicators into corresponding letter grades that will help flag diff |
| HumanEval_81__p2 | kept | `grades` → `grades` | . The system will use these letter grades to categorize students i |
| HumanEval_81__p2 | kept | `grades` → `grades` | ts into different risk tiers, with grades below C+ typically trigg |
| HumanEval_81__p2 | kept | `grades` → `grades` | formance, and the resulting letter grades will create a temporal v |
| HumanEval_81__p2 | kept | `grades` → `grades` | rade assignment. The output letter grades will be used in automate |
| HumanEval_81__p3 | kept | `grades` → `grades` | ages (GPAs) to standardized letter grades for academic transcripts |
| HumanEval_81__p3 | kept | `grades` → `grades` | es into their corresponding letter grades. The function must proce |
| HumanEval_81__p3 | kept | `grades` → `grades` | usly and return an array of letter grades in the same order as the |
| HumanEval_81__p3 | kept | `grades` → `grades` | ive. The system should process the grades without modifying the or |
| HumanEval_81__p3 | kept | `grades` → `grades` | s to large class sizes. All letter grades must be returned in the  |
| HumanEval_81__p4 | kept | `grades` → `grades` | e metrics into standardized letter grades for academic records. Th |
| HumanEval_81__p4 | kept | `grades` → `grades` | cal GPAs into corresponding letter grades following a standardized |
| HumanEval_81__p4 | kept | `grades` → `grades` |  4.0 and assign appropriate letter grades from A+ to E. The letter |
| HumanEval_81__p4 | kept | `grades` → `grades` | rn a corresponding array of letter grades. The system should maint |
| HumanEval_81__p4 | kept | `grades` → `grades` | n an array of corresponding letter grades based on these threshold |
| HumanEval_81__p5 | kept | `grades` → `grades` | nce metrics into meaningful letter grades to provide clear feedbac |
| HumanEval_81__p5 | kept | `grades` → `grades` | t these numerical GPAs into letter grades.⏎⏎The platform needs to  |
| HumanEval_81__p5 | kept | `grades` → `grades` | ction that converts GPAs to letter grades using the following scal |
| HumanEval_81__p5 | kept | `grades` → `grades` | rn a corresponding array of letter grades, maintaining the order o |
| HumanEval_81__p5 | kept | `grades` → `grades` | automated system uses these letter grades to adjust the complexity |
| HumanEval_82__orig | kept | `string` → `string` | """Write a function that takes a string and returns True if the  |
| HumanEval_82__orig | kept | `string` → `string` | s a string and returns True if the string⏎    length is a prime nu |
| HumanEval_82__orig | renamed | `prime_length` → `f` | r False otherwise⏎    Examples⏎    prime_length('Hello') == True⏎    pri |
| HumanEval_82__orig | renamed | `prime_length` → `f` |  prime_length('Hello') == True⏎    prime_length('abcdcba') == True⏎    p |
| HumanEval_82__orig | renamed | `prime_length` → `f` | rime_length('abcdcba') == True⏎    prime_length('kittens') == True⏎    p |
| HumanEval_82__orig | renamed | `prime_length` → `f` | rime_length('kittens') == True⏎    prime_length('orange') == False⏎    " |
| HumanEval_83__orig | renamed | `n` → `a` | """⏎    Given a positive integer n, return the count of the |
| HumanEval_83__orig | renamed | `n` → `a` | return the count of the numbers of n-digit⏎    positive integ |
| HumanEval_83__p1 | renamed | `n` → `a` | possible transaction IDs of length n could be flagged for rev |
| HumanEval_83__p1 | renamed | `n` → `a` | ach transaction ID must be exactly n digits long and contain  |
| HumanEval_83__p2 | renamed | `n` → `a` | that the numbers must have exactly n digits, where n represen |
| HumanEval_83__p2 | renamed | `n` → `a` |  must have exactly n digits, where n represents the current d |
| HumanEval_83__p3 | renamed | `n` → `a` | sible patient risk codes of length n could be assigned to ind |
| HumanEval_83__p3 | renamed | `n` → `a` |  with 1. Each code must be exactly n digits long and contain  |
| HumanEval_83__p3 | renamed | `n` → `a` | tain only positive integers, where n represents the standardi |
| HumanEval_83__p4 | renamed | `n` → `a` | deration system where post IDs are n-digit positive integers, |
| HumanEval_83__p5 | renamed | `n` → `a` | lized learning system that assigns n-digit student identifica |
| HumanEval_83__p5 | renamed | `n` → `a` | itive integers and contain exactly n digits, with no leading  |
| HumanEval_84__orig | renamed | `N` → `a` | """Given a positive integer N, return the total sum of |
| HumanEval_84__orig | renamed | `N` → `a` | nary.⏎    ⏎    Example⏎        For N = 1000, the sum of digit |
| HumanEval_84__orig | renamed | `N` → `a` |  output should be "1".⏎        For N = 150, the sum of digits |
| HumanEval_84__orig | renamed | `N` → `a` | utput should be "110".⏎        For N = 147, the sum of digits |
| HumanEval_84__orig | renamed | `N` → `a` | 100".⏎    ⏎    Variables:⏎        @N integer⏎             Con |
| HumanEval_84__orig | renamed | `N` → `a` | eger⏎             Constraints: 0 ≤ N ≤ 10000.⏎    Output:⏎    |
| HumanEval_84__p2 | renamed | `N` → `a` | ven a transaction amount in cents (N), calculate the sum of a |
| HumanEval_84__p3 | renamed | `N` → `a` | l count of occupied parking spaces N in a specific zone, calc |
| HumanEval_84__p4 | renamed | `N` → `a` | n a post's total interaction count N (sum of likes, shares, a |
| HumanEval_84__p4 | renamed | `N` → `a` |  visibility. The interaction count N cannot exceed 10000 to m |
| HumanEval_84__p5 | renamed | `N` → `a` | assigned an aggregate health score N based on their vital sig |
| HumanEval_84__p5 | renamed | `N` → `a` |  "110". The aggregate health score N must be between 0 and 10 |
| HumanEval_85__orig | renamed | `lst` → `a` | Given a non-empty list of integers lst. add the even elements t |
| HumanEval_85__orig | kept | `add` → `add` |  a non-empty list of integers lst. add the even elements that a |
| HumanEval_85__orig | renamed | `add` → `f` |  indices..⏎⏎⏎    Examples:⏎        add([4, 2, 6, 7]) ==> 2 ⏎    |
| HumanEval_86__orig | renamed | `anti_shuffle` → `f` | he sentence.⏎⏎    For example:⏎    anti_shuffle('Hi') returns 'Hi'⏎    a |
| HumanEval_86__orig | renamed | `anti_shuffle` → `f` | nti_shuffle('Hi') returns 'Hi'⏎    anti_shuffle('hello') returns 'ehllo' |
| HumanEval_86__orig | renamed | `anti_shuffle` → `f` | uffle('hello') returns 'ehllo'⏎    anti_shuffle('Hello World!!!') return |
| HumanEval_87__orig | renamed | `lst` → `a` | erent number of columns.⏎    Given lst, and integer x, find int |
| HumanEval_87__orig | renamed | `x` → `b` | olumns.⏎    Given lst, and integer x, find integers x in the  |
| HumanEval_87__orig | renamed | `x` → `b` |  lst, and integer x, find integers x in the list,⏎    and ret |
| HumanEval_87__orig | renamed | `get_row` → `f` | ding order.⏎    ⏎    Examples:⏎    get_row([⏎      [1,2,3,4,5,6],⏎  |
| HumanEval_87__orig | renamed | `get_row` → `f` | 1, 4), (1, 0), (2, 5), (2, 0)]⏎    get_row([], 1) == []⏎    get_row |
| HumanEval_87__orig | renamed | `get_row` → `f` | , 0)]⏎    get_row([], 1) == []⏎    get_row([[], [1], [1, 2, 3]], 3) |
| HumanEval_89__orig | renamed | `encrypt` → `f` | """Create a function encrypt that takes a string as a |
| HumanEval_89__orig | renamed | `encrypt` → `f` | o two places.⏎    For example:⏎    encrypt('hi') returns 'lm'⏎    e |
| HumanEval_89__orig | renamed | `encrypt` → `f` |     encrypt('hi') returns 'lm'⏎    encrypt('asdfghjkl') returns 'ew |
| HumanEval_89__orig | renamed | `encrypt` → `f` | sdfghjkl') returns 'ewhjklnop'⏎    encrypt('gf') returns 'kj'⏎    e |
| HumanEval_89__orig | renamed | `encrypt` → `f` |     encrypt('gf') returns 'kj'⏎    encrypt('et') returns 'ix'⏎    " |
| HumanEval_91__orig | renamed | `is_bored` → `f` |  '!'.⏎   ⏎    For example:⏎    >>> is_bored("Hello world")⏎    0⏎    |
| HumanEval_91__orig | renamed | `is_bored` → `f` | bored("Hello world")⏎    0⏎    >>> is_bored("The sky is blue. The su |
| HumanEval_91__p1 | renamed | `is_bored` → `f` | engagement assessment.⏎    ⏎    >>>is_bored("Hello world")⏎    0⏎    |
| HumanEval_91__p1 | renamed | `is_bored` → `f` | _bored("Hello world")⏎    0⏎    >>>is_bored("The sky is blue. The su |
| HumanEval_91__p2 | renamed | `is_bored` → `f` | incomplete statements.⏎    ⏎    >>>is_bored("Hello world")⏎    0⏎    |
| HumanEval_91__p2 | renamed | `is_bored` → `f` | _bored("Hello world")⏎    0⏎    >>>is_bored("The sky is blue. The su |
| HumanEval_91__p3 | renamed | `is_bored` → `f` | nt filtering pipeline.⏎    ⏎    >>>is_bored("Hello world")⏎    0⏎    |
| HumanEval_91__p3 | renamed | `is_bored` → `f` | _bored("Hello world")⏎    0⏎    >>>is_bored("The sky is blue. The su |
| HumanEval_91__p4 | renamed | `is_bored` → `f` | onal statements found.⏎    ⏎    >>>is_bored("Hello world")⏎    0⏎    |
| HumanEval_91__p4 | renamed | `is_bored` → `f` | _bored("Hello world")⏎    0⏎    >>>is_bored("The sky is blue. The su |
| HumanEval_91__p5 | renamed | `is_bored` → `f` | the learning material.⏎    ⏎    >>>is_bored("Hello world")⏎    0⏎    |
| HumanEval_91__p5 | renamed | `is_bored` → `f` | _bored("Hello world")⏎    0⏎    >>>is_bored("The sky is blue. The su |
| HumanEval_92__orig | renamed | `any_int` → `f` | other cases.⏎    ⏎    Examples⏎    any_int(5, 2, 7) ➞ True⏎    ⏎    |
| HumanEval_92__orig | renamed | `any_int` → `f` |   any_int(5, 2, 7) ➞ True⏎    ⏎    any_int(3, 2, 2) ➞ False⏎⏎    an |
| HumanEval_92__orig | renamed | `any_int` → `f` | ⏎    any_int(3, 2, 2) ➞ False⏎⏎    any_int(3, -2, 1) ➞ True⏎    ⏎   |
| HumanEval_92__orig | renamed | `any_int` → `f` |  any_int(3, -2, 1) ➞ True⏎    ⏎    any_int(3.6, -2.2, 2) ➞ False⏎   |
| HumanEval_93__orig | kept | `message` → `message` | ⏎    Write a function that takes a message, and encodes in such a ⏎ |
| HumanEval_93__orig | kept | `message` → `message` | s, replaces all vowels in ⏎    the message with the letter that app |
| HumanEval_93__orig | renamed | `encode` → `f` | tters. ⏎    ⏎    Examples:⏎    >>> encode('test')⏎    'TGST'⏎    > |
| HumanEval_93__orig | renamed | `encode` → `f` |  encode('test')⏎    'TGST'⏎    >>> encode('This is a message')⏎    |
| HumanEval_93__p1 | renamed | `encode` → `f` | sible encoding scheme.⏎    ⏎    >>>encode('test')⏎    'TGST'⏎    > |
| HumanEval_93__p1 | renamed | `encode` → `f` | >>encode('test')⏎    'TGST'⏎    >>>encode('This is a message')⏎    |
| HumanEval_93__p2 | renamed | `encode` → `f` | ernal banking systems.⏎    ⏎    >>>encode('test')⏎    'TGST'⏎    > |
| HumanEval_93__p2 | renamed | `encode` → `f` | >>encode('test')⏎    'TGST'⏎    >>>encode('This is a message')⏎    |
| HumanEval_93__p3 | renamed | `encode` → `f` | rmation when received.⏎    ⏎    >>>encode('test')⏎    'TGST'⏎    > |
| HumanEval_93__p3 | renamed | `encode` → `f` | >>encode('test')⏎    'TGST'⏎    >>>encode('This is a message')⏎    |
| HumanEval_93__p4 | renamed | `encode` → `f` | to direct observation.⏎    ⏎    >>>encode('test')⏎    'TGST'⏎    > |
| HumanEval_93__p4 | renamed | `encode` → `f` | >>encode('test')⏎    'TGST'⏎    >>>encode('This is a message')⏎    |
| HumanEval_93__p5 | renamed | `encode` → `f` | asic level of privacy.⏎    ⏎    >>>encode('test')⏎    'TGST'⏎    > |
| HumanEval_93__p5 | renamed | `encode` → `f` | >>encode('test')⏎    'TGST'⏎    >>>encode('This is a message')⏎    |
| HumanEval_94__orig | renamed | `lst` → `a` | its digits.⏎⏎    Examples:⏎    For lst = [0,3,2,1,3,5,7,4,5,5,5 |
| HumanEval_94__orig | renamed | `lst` → `a` | 3] the output should be 10⏎    For lst = [1,0,1,8,2,4597,2,1,3, |
| HumanEval_94__orig | renamed | `lst` → `a` | 1] the output should be 25⏎    For lst = [1,3,1,32,5107,34,8327 |
| HumanEval_94__orig | renamed | `lst` → `a` | 3] the output should be 13⏎    For lst = [0,724,32,71,99,32,6,0 |
| HumanEval_94__orig | renamed | `lst` → `a` | 6] the output should be 11⏎    For lst = [0,81,12,3,1,21] the o |
| HumanEval_94__orig | renamed | `lst` → `a` | 21] the output should be 3⏎    For lst = [0,8,1,2,1,7] the outp |
| HumanEval_95__orig | renamed | `check_dict_case` → `f` | ionary is empty.⏎    Examples:⏎    check_dict_case({"a":"apple", "b":"banan |
| HumanEval_95__orig | renamed | `check_dict_case` → `f` | "banana"}) should return True.⏎    check_dict_case({"a":"apple", "A":"banan |
| HumanEval_95__orig | renamed | `check_dict_case` → `f` | banana"}) should return False.⏎    check_dict_case({"a":"apple", 8:"banana" |
| HumanEval_95__orig | renamed | `check_dict_case` → `f` | "apple"}) should return False.⏎    check_dict_case({"Name":"John", "Age":"3 |
| HumanEval_95__orig | renamed | `check_dict_case` → `f` | ouston"}) should return False.⏎    check_dict_case({"STATE":"NC", "ZIP":"12 |
| HumanEval_97__orig | renamed | `multiply` → `f` | is always valid.⏎    Examples:⏎    multiply(148, 412) should return  |
| HumanEval_97__orig | renamed | `multiply` → `f` | ly(148, 412) should return 16.⏎    multiply(19, 28) should return 72 |
| HumanEval_97__orig | renamed | `multiply` → `f` | iply(19, 28) should return 72.⏎    multiply(2020, 1851) should retur |
| HumanEval_97__orig | renamed | `multiply` → `f` | y(2020, 1851) should return 0.⏎    multiply(14,-15) should return 20 |
| HumanEval_97__p4 | kept | `multiply` → `multiply` | action amount. The function should multiply these two single digits  |
| HumanEval_97__p5 | kept | `multiply` → `multiply` | ssment scores. The function should multiply only the rightmost digit |
| HumanEval_98__orig | renamed | `s` → `a` | """⏎    Given a string s, count the number of upp |
| HumanEval_98__orig | renamed | `count_upper` → `f` | indices.⏎    ⏎    For example:⏎    count_upper('aBCdEf') returns 1⏎     |
| HumanEval_98__orig | renamed | `count_upper` → `f` | ount_upper('aBCdEf') returns 1⏎    count_upper('abcdefg') returns 0⏎    |
| HumanEval_98__orig | renamed | `count_upper` → `f` | unt_upper('abcdefg') returns 0⏎    count_upper('dBBE') returns 0⏎    "" |
| HumanEval_99__orig | kept | `value` → `value` |     Create a function that takes a value (string) representing a  |
| HumanEval_99__orig | renamed | `closest_integer` → `f` | y from zero.⏎⏎    Examples⏎    >>> closest_integer("10")⏎    10⏎    >>> clo |
| HumanEval_99__orig | renamed | `closest_integer` → `f` | osest_integer("10")⏎    10⏎    >>> closest_integer("15.3")⏎    15⏎⏎    Note |
| HumanEval_99__orig | renamed | `closest_integer` → `f` |    farthest from zero. For example closest_integer("14.5") should⏎    retur |
| HumanEval_99__orig | renamed | `closest_integer` → `f` | r("14.5") should⏎    return 15 and closest_integer("-14.5") should return - |
| HumanEval_99__p1 | kept | `value` → `value` | hould round to the larger absolute value to ensure conservative f |
| HumanEval_99__p1 | renamed | `closest_integer` → `f` | r suspicious activity.⏎    ⏎    >>>closest_integer("10")⏎    10⏎    >>>clos |
| HumanEval_99__p1 | renamed | `closest_integer` → `f` | losest_integer("10")⏎    10⏎    >>>closest_integer("15.3")⏎    15⏎    """ |
| HumanEval_99__p2 | renamed | `closest_integer` → `f` |  in scores below zero.⏎    ⏎    >>>closest_integer("10")⏎    10⏎    >>>clos |
| HumanEval_99__p2 | renamed | `closest_integer` → `f` | losest_integer("10")⏎    10⏎    >>>closest_integer("15.3")⏎    15⏎    """ |
| HumanEval_99__p3 | renamed | `closest_integer` → `f` | tments to base scores.⏎    ⏎    >>>closest_integer("10")⏎    10⏎    >>>clos |
| HumanEval_99__p3 | renamed | `closest_integer` → `f` | losest_integer("10")⏎    10⏎    >>>closest_integer("15.3")⏎    15⏎    """ |
| HumanEval_99__p4 | kept | `value` → `value` | challenging level (higher absolute value) to encourage growth. Fo |
| HumanEval_99__p4 | renamed | `closest_integer` → `f` | the learning platform.⏎    ⏎    >>>closest_integer("10")⏎    10⏎    >>>clos |
| HumanEval_99__p4 | renamed | `closest_integer` → `f` | losest_integer("10")⏎    10⏎    >>>closest_integer("15.3")⏎    15⏎    """ |
| HumanEval_99__p5 | renamed | `closest_integer` → `f` | ns from normal ranges.⏎    ⏎    >>>closest_integer("10")⏎    10⏎    >>>clos |
| HumanEval_99__p5 | renamed | `closest_integer` → `f` | losest_integer("10")⏎    10⏎    >>>closest_integer("15.3")⏎    15⏎    """ |
| HumanEval_100__orig | renamed | `n` → `a` | """⏎    Given a positive integer n, you have to make a pile |
| HumanEval_100__orig | renamed | `n` → `a` | eger n, you have to make a pile of n levels of stones.⏎    Th |
| HumanEval_100__orig | renamed | `n` → `a` | of stones.⏎    The first level has n stones.⏎    The number o |
| HumanEval_100__orig | renamed | `n` → `a` | :⏎        - the next odd number if n is odd.⏎        - the ne |
| HumanEval_100__orig | renamed | `n` → `a` | ⏎        - the next even number if n is even.⏎    Return the  |
| HumanEval_100__orig | renamed | `make_a_pile` → `f` | evel (i+1).⏎⏎    Examples:⏎    >>> make_a_pile(3)⏎    [3, 5, 7]⏎    """ |
| HumanEval_100__p1 | renamed | `n` → `a` | utward. Given the number of zones (n), you must determine the |
| HumanEval_100__p1 | renamed | `n` → `a` | The central zone (Zone 1) requires n vehicles. For subsequent |
| HumanEval_100__p1 | renamed | `make_a_pile` → `f` | ity's expanding zones.⏎    ⏎    >>>make_a_pile(3)⏎    [3, 5, 7]⏎    """ |
| HumanEval_100__p2 | renamed | `n` → `a` | student's initial assessment score n. The first level should  |
| HumanEval_100__p2 | renamed | `n` → `a` |  n. The first level should contain n study materials, and sub |
| HumanEval_100__p2 | renamed | `n` → `a` | generating levels until it reaches n total levels, creating a |
| HumanEval_100__p2 | renamed | `make_a_pile` → `f` | priate learning curve.⏎    ⏎    >>>make_a_pile(3)⏎    [3, 5, 7]⏎    """ |
| HumanEval_100__p3 | renamed | `n` → `a` | ing with the ground floor that has n parking spaces, each sub |
| HumanEval_100__p3 | renamed | `n` → `a` |  next even number of spaces. Given n as the ground floor capa |
| HumanEval_100__p3 | renamed | `n` → `a` | structure, where the structure has n total levels. Return a l |
| HumanEval_100__p3 | renamed | `make_a_pile` → `f` | ehicles across levels.⏎    ⏎    >>>make_a_pile(3)⏎    [3, 5, 7]⏎    """ |
| HumanEval_100__p4 | renamed | `n` → `a` | ⏎    A patient is currently taking n different medications, a |
| HumanEval_100__p4 | renamed | `n` → `a` | with the first interval containing n medications, subsequent  |
| HumanEval_100__p4 | renamed | `n` → `a` | ctions. This pattern continues for n intervals, helping pharm |
| HumanEval_100__p4 | renamed | `make_a_pile` → `f` | rescribed medications.⏎    ⏎    >>>make_a_pile(3)⏎    [3, 5, 7]⏎    """ |
| HumanEval_100__p5 | renamed | `n` → `a` | into priority tiers, starting with n initial routes in the hi |
| HumanEval_100__p5 | renamed | `n` → `a` | s. This organization continues for n tiers total, creating a  |
| HumanEval_100__p5 | renamed | `make_a_pile` → `f` | fferent service areas.⏎    ⏎    >>>make_a_pile(3)⏎    [3, 5, 7]⏎    """ |
| HumanEval_102__orig | renamed | `x` → `a` | unction takes two positive numbers x and y and returns the⏎   |
| HumanEval_102__orig | renamed | `x` → `a` | teger number that is in the range [x, y] inclusive. If ⏎    t |
| HumanEval_102__orig | renamed | `y` → `b` | n takes two positive numbers x and y and returns the⏎    bigg |
| HumanEval_102__orig | renamed | `y` → `b` | er number that is in the range [x, y] inclusive. If ⏎    ther |
| HumanEval_102__orig | renamed | `choose_num` → `f` | d return -1.⏎⏎    For example:⏎    choose_num(12, 15) = 14⏎    choose_ |
| HumanEval_102__orig | renamed | `choose_num` → `f` | e:⏎    choose_num(12, 15) = 14⏎    choose_num(13, 12) = -1⏎    """ |
| HumanEval_102__p1 | renamed | `x` → `a` | ven a minimum required attendance (x) and maximum venue capac |
| HumanEval_102__p1 | renamed | `y` → `b` | ce (x) and maximum venue capacity (y) for a social event, dev |
| HumanEval_102__p3 | renamed | `x` → `a` | ndow with a minimum safe dosage of x milligrams and maximum s |
| HumanEval_102__p3 | renamed | `y` → `b` | ligrams and maximum safe dosage of y milligrams, determine th |
| HumanEval_102__p4 | renamed | `x` → `a` | ng system, given a lower threshold x and upper threshold y fo |
| HumanEval_102__p4 | renamed | `x` → `a` | n the clinically acceptable range [x, y]. The alert trigger p |
| HumanEval_102__p4 | renamed | `y` → `b` | er threshold x and upper threshold y for a specific health me |
| HumanEval_102__p4 | renamed | `y` → `b` | he clinically acceptable range [x, y]. The alert trigger poin |
| HumanEval_102__p5 | renamed | `x` → `a` | ading benchmarks. Given two scores x and y representing the l |
| HumanEval_102__p5 | renamed | `y` → `b` | benchmarks. Given two scores x and y representing the lower a |
| HumanEval_103__orig | renamed | `n` → `a` | ou are given two positive integers n and m, and your task is  |
| HumanEval_103__orig | renamed | `n` → `a` | e⏎    average of the integers from n through m (including n a |
| HumanEval_103__orig | renamed | `n` → `a` | tegers from n through m (including n and m). ⏎    Round the a |
| HumanEval_103__orig | renamed | `n` → `a` | and convert that to binary.⏎    If n is greater than m, retur |
| HumanEval_103__orig | renamed | `m` → `b` |  given two positive integers n and m, and your task is to com |
| HumanEval_103__orig | renamed | `m` → `b` | age of the integers from n through m (including n and m). ⏎   |
| HumanEval_103__orig | renamed | `m` → `b` |  from n through m (including n and m). ⏎    Round the answer  |
| HumanEval_103__orig | renamed | `m` → `b` | o binary.⏎    If n is greater than m, return -1.⏎    Example: |
| HumanEval_103__orig | renamed | `rounded_avg` → `f` | han m, return -1.⏎    Example:⏎    rounded_avg(1, 5) => "0b11"⏎    roun |
| HumanEval_103__orig | renamed | `rounded_avg` → `f` |    rounded_avg(1, 5) => "0b11"⏎    rounded_avg(7, 5) => -1⏎    rounded_ |
| HumanEval_103__orig | renamed | `rounded_avg` → `f` | 1"⏎    rounded_avg(7, 5) => -1⏎    rounded_avg(10, 20) => "0b1111"⏎     |
| HumanEval_103__orig | renamed | `rounded_avg` → `f` | ounded_avg(10, 20) => "0b1111"⏎    rounded_avg(20, 33) => "0b11010"⏎    |
| HumanEval_103__p1 | renamed | `n` → `a` | . Given a starting transaction ID (n) and ending transaction  |
| HumanEval_103__p1 | renamed | `m` → `b` |  ID (n) and ending transaction ID (m), compute the average of |
| HumanEval_103__p2 | renamed | `n` → `a` | ng period. Given the starting day (n) and ending day (m) of t |
| HumanEval_103__p2 | renamed | `n` → `a` | ge risk score across all days from n to m inclusive, where ea |
| HumanEval_103__p2 | renamed | `m` → `b` | e starting day (n) and ending day (m) of the monitoring perio |
| HumanEval_103__p2 | renamed | `m` → `b` | sk score across all days from n to m inclusive, where each da |
| HumanEval_103__p3 | renamed | `n` → `a` | . Given a starting transaction ID (n) and ending transaction  |
| HumanEval_103__p3 | renamed | `n` → `a` | s in that range (inclusive of both n and m), round it to the  |
| HumanEval_103__p3 | renamed | `m` → `b` |  ID (n) and ending transaction ID (m) of a suspicious sequenc |
| HumanEval_103__p3 | renamed | `m` → `b` | hat range (inclusive of both n and m), round it to the neares |
| HumanEval_103__p4 | renamed | `n` → `a` | on. Given the starting vehicle ID (n) and ending vehicle ID ( |
| HumanEval_103__p4 | renamed | `m` → `b` | icle ID (n) and ending vehicle ID (m) in your maintenance seq |
| HumanEval_103__p5 | renamed | `n` → `a` | ore based on their starting level (n) and target level (m) in |
| HumanEval_103__p5 | renamed | `m` → `b` | arting level (n) and target level (m) in a learning module. C |
| HumanEval_104__orig | renamed | `x` → `a` | "Given a list of positive integers x. return a sorted list of |
| HumanEval_104__orig | renamed | `unique_digits` → `f` | der.⏎    ⏎    For example:⏎    >>> unique_digits([15, 33, 1422, 1])⏎    [ |
| HumanEval_104__orig | renamed | `unique_digits` → `f` |  1422, 1])⏎    [1, 15, 33]⏎    >>> unique_digits([152, 323, 1422, 10])⏎   |
| HumanEval_104__p1 | renamed | `unique_digits` → `f` | r attendance patterns.⏎    ⏎    >>>unique_digits([15, 33, 1422, 1])⏎    [ |
| HumanEval_104__p1 | renamed | `unique_digits` → `f` | , 1422, 1])⏎    [1, 15, 33]⏎    >>>unique_digits([152, 323, 1422, 10])⏎   |
| HumanEval_104__p2 | renamed | `unique_digits` → `f` | l's safety guidelines.⏎    ⏎    >>>unique_digits([15, 33, 1422, 1])⏎    [ |
| HumanEval_104__p2 | renamed | `unique_digits` → `f` | , 1422, 1])⏎    [1, 15, 33]⏎    >>>unique_digits([152, 323, 1422, 10])⏎   |
| HumanEval_104__p3 | renamed | `unique_digits` → `f` | om the final analysis.⏎    ⏎    >>>unique_digits([15, 33, 1422, 1])⏎    [ |
| HumanEval_104__p3 | renamed | `unique_digits` → `f` | , 1422, 1])⏎    [1, 15, 33]⏎    >>>unique_digits([152, 323, 1422, 10])⏎   |
| HumanEval_104__p4 | renamed | `unique_digits` → `f` | xclusively odd digits.⏎    ⏎    >>>unique_digits([15, 33, 1422, 1])⏎    [ |
| HumanEval_104__p4 | renamed | `unique_digits` → `f` | , 1422, 1])⏎    [1, 15, 33]⏎    >>>unique_digits([152, 323, 1422, 10])⏎   |
| HumanEval_104__p5 | renamed | `unique_digits` → `f` | loan approval process.⏎    ⏎    >>>unique_digits([15, 33, 1422, 1])⏎    [ |
| HumanEval_104__p5 | renamed | `unique_digits` → `f` | , 1422, 1])⏎    [1, 15, 33]⏎    >>>unique_digits([152, 323, 1422, 10])⏎   |
| HumanEval_105__orig | renamed | `arr` → `a` | ", "Nine".⏎⏎    For example:⏎      arr = [2, 1, 1, 4, 5, 8, 2,  |
| HumanEval_105__orig | renamed | `arr` → `a` | 5, 8, 2, 3]   ⏎            -> sort arr -> [1, 1, 2, 2, 3, 4, 5, |
| HumanEval_105__orig | renamed | `arr` → `a` | , 4, 5, 8] ⏎            -> reverse arr -> [8, 5, 4, 3, 2, 2, 1, |
| HumanEval_105__orig | renamed | `arr` → `a` | mpty, return an empty array:⏎      arr = []⏎      return []⏎    |
| HumanEval_105__orig | renamed | `arr` → `a` | ny strange number ignore it:⏎      arr = [1, -1 , 55] ⏎         |
| HumanEval_105__orig | renamed | `arr` → `a` |  [1, -1 , 55] ⏎            -> sort arr -> [-1, 1, 55]⏎          |
| HumanEval_105__orig | renamed | `arr` → `a` | [-1, 1, 55]⏎            -> reverse arr -> [55, 1, -1]⏎      ret |
| HumanEval_106__orig | renamed | `n` → `a` | mplement the function f that takes n as a parameter,⏎    and  |
| HumanEval_106__orig | renamed | `n` → `a` | er,⏎    and returns a list of size n, such that the value of  |
| HumanEval_106__p1 | renamed | `n` → `a` | t processes data for a sequence of n bus stops along a route. |
| HumanEval_106__p1 | renamed | `n` → `a` |  return these calculations for all n stops in order, helping  |
| HumanEval_106__p2 | renamed | `n` → `a` | odel should generate forecasts for n consecutive time periods |
| HumanEval_106__p3 | renamed | `n` → `a` | ity scores for each zone from 1 to n. For even-numbered zones |
| HumanEval_106__p4 | renamed | `n` → `a` | ions. The system takes a parameter n representing the number  |
| HumanEval_106__p4 | renamed | `n` → `a` | to analyze, and produces a list of n recommendation scores. F |
| HumanEval_106__p5 | renamed | `n` → `a` | assenger loads at each stop. Given n bus stops along the rout |
| HumanEval_106__p5 | renamed | `n` → `a` |  should return predictions for all n stops in order. The pred |
| HumanEval_107__orig | renamed | `n` → `a` | """⏎    Given a positive integer n, return a tuple that has |
| HumanEval_107__orig | renamed | `n` → `a` | omes that fall within the range(1, n), inclusive.⏎⏎    Exampl |
| HumanEval_107__orig | renamed | `n` → `a` | re odd.⏎⏎    Note:⏎        1. 1 <= n <= 10^3⏎        2. retur |
| HumanEval_107__p1 | renamed | `n` → `a` | es up to a given maximum threshold n. These benchmark scores  |
| HumanEval_107__p1 | renamed | `n` → `a` | n a maximum credit score threshold n, determine how many stab |
| HumanEval_107__p1 | renamed | `n` → `a` | ) exist within the range from 1 to n, inclusive. Return these |
| HumanEval_107__p1 | renamed | `n` → `a` | ates within the constraints of 1 ≤ n ≤ 1000, and every palind |
| HumanEval_107__p2 | renamed | `n` → `a` | sment. Given a database containing n patient records (where n |
| HumanEval_107__p2 | renamed | `n` → `a` | ontaining n patient records (where n represents the total num |
| HumanEval_107__p2 | renamed | `n` → `a` | indromes) within the range of 1 to n, inclusive. For example, |
| HumanEval_107__p3 | renamed | `n` → `a` | ally from 1 up to a maximum number n, where palindromic IDs a |
| HumanEval_107__p3 | renamed | `n` → `a` | en the maximum portfolio ID number n in the system, determine |
| HumanEval_107__p4 | renamed | `n` → `a` | ) exist within the range from 1 to n, inclusive. Priority rou |
| HumanEval_107__p4 | renamed | `n` → `a` | dard routes. For system stability, n is guaranteed to be betw |
| HumanEval_107__p5 | renamed | `n` → `a` | s. Given a maximum score threshold n, determine how many even |
| HumanEval_107__p5 | renamed | `n` → `a` | indromic scores exist from 1 up to n (inclusive). Even palind |
| HumanEval_107__p5 | renamed | `n` → `a` | cores. The maximum score threshold n will be between 1 and 10 |
| HumanEval_108__orig | renamed | `count_nums` → `f` | """⏎    Write a function count_nums which takes an array of  |
| HumanEval_108__orig | renamed | `count_nums` → `f` | igned digits -1, 2, and 3.⏎    >>> count_nums([]) == 0⏎    >>> count_n |
| HumanEval_108__orig | renamed | `count_nums` → `f` |    >>> count_nums([]) == 0⏎    >>> count_nums([-1, 11, -11]) == 1⏎     |
| HumanEval_108__orig | renamed | `count_nums` → `f` | t_nums([-1, 11, -11]) == 1⏎    >>> count_nums([1, 1, 2]) == 3⏎    """ |
| HumanEval_109__orig | renamed | `arr` → `a` |  have an array 'arr' of N integers arr[1], arr[2], ..., arr[N]. |
| HumanEval_109__orig | renamed | `arr` → `a` |  array 'arr' of N integers arr[1], arr[2], ..., arr[N].The⏎     |
| HumanEval_109__orig | renamed | `arr` → `a` | of N integers arr[1], arr[2], ..., arr[N].The⏎    numbers in th |
| HumanEval_109__orig | renamed | `move_one_ball` → `f` | ements.⏎⏎    For Example:⏎    ⏎    move_one_ball([3, 4, 5, 1, 2])==>True⏎ |
| HumanEval_109__orig | renamed | `move_one_ball` → `f` |  achieved for the given array.⏎    move_one_ball([3, 5, 4, 1, 2])==>False |
| HumanEval_110__orig | renamed | `lst1` → `a` |  elements⏎    between them to make lst1 a list of only even numb |
| HumanEval_110__orig | renamed | `lst1` → `a` | mber of exchanged elements between lst1 and lst2.⏎    If it is p |
| HumanEval_110__orig | renamed | `lst1` → `a` | e to exchange elements between the lst1 and lst2 to make⏎    all |
| HumanEval_110__orig | renamed | `lst1` → `a` | t2 to make⏎    all the elements of lst1 to be even, return "YES" |
| HumanEval_110__orig | renamed | `lst2` → `b` | xchanged elements between lst1 and lst2.⏎    If it is possible t |
| HumanEval_110__orig | renamed | `lst2` → `b` | ange elements between the lst1 and lst2 to make⏎    all the elem |
| HumanEval_110__orig | kept | `exchange` → `exchange` | ether it is possible to perform an exchange of elements⏎    between  |
| HumanEval_110__orig | kept | `exchange` → `exchange` | and lst2.⏎    If it is possible to exchange elements between the lst |
| HumanEval_110__orig | renamed | `exchange` → `f` |  return "NO".⏎    For example:⏎    exchange([1, 2, 3, 4], [1, 2, 3,  |
| HumanEval_110__orig | renamed | `exchange` → `f` |  3, 4], [1, 2, 3, 4]) => "YES"⏎    exchange([1, 2, 3, 4], [1, 5, 3,  |
| HumanEval_110__p2 | kept | `exchange` → `exchange` | determine whether it's possible to exchange routes between the prima |
| HumanEval_110__p3 | kept | `exchange` → `exchange` | ank, determine if it's possible to exchange questions between these  |
| HumanEval_110__p3 | kept | `exchange` → `exchange` | sts of difficulty ratings, and the exchange process should consider  |
| HumanEval_112__orig | renamed | `s` → `a` | "Task⏎    We are given two strings s and c, you have to delet |
| HumanEval_112__orig | renamed | `s` → `a` | e to deleted all the characters in s that are equal to any ch |
| HumanEval_112__orig | renamed | `s` → `a` | for the check.⏎    Example⏎    For s = "abcde", c = "ae", the |
| HumanEval_112__orig | renamed | `s` → `a` | lt should be ('bcd',False)⏎    For s = "abcdef", c = "b"  the |
| HumanEval_112__orig | renamed | `s` → `a` |  should be ('acdef',False)⏎    For s = "abcdedcba", c = "ab", |
| HumanEval_112__orig | renamed | `c` → `b` |     We are given two strings s and c, you have to deleted all |
| HumanEval_112__orig | renamed | `c` → `b` | that are equal to any character in c⏎    then check if the re |
| HumanEval_112__orig | renamed | `c` → `b` | .⏎    Example⏎    For s = "abcde", c = "ae", the result shoul |
| HumanEval_112__orig | renamed | `c` → `b` | 'bcd',False)⏎    For s = "abcdef", c = "b"  the result should |
| HumanEval_112__orig | renamed | `c` → `b` | f',False)⏎    For s = "abcdedcba", c = "ab", the result shoul |
| HumanEval_113__orig | renamed | `odd_count` → `f` | i'th string of the input.⏎⏎    >>> odd_count(['1234567'])⏎    ["the n |
| HumanEval_113__orig | renamed | `odd_count` → `f` | e str4ng 4 of the 4nput."]⏎    >>> odd_count(['3',"11111111"])⏎    [" |
| HumanEval_113__p1 | renamed | `odd_count` → `f` | actice session string.⏎    ⏎    >>>odd_count(['1234567'])⏎    ["the n |
| HumanEval_113__p1 | renamed | `odd_count` → `f` | he str4ng 4 of the 4nput."]⏎    >>>odd_count(['3',"11111111"])⏎    [" |
| HumanEval_113__p2 | renamed | `odd_count` → `f` | rse drug interactions.⏎    ⏎    >>>odd_count(['1234567'])⏎    ["the n |
| HumanEval_113__p2 | renamed | `odd_count` → `f` | he str4ng 4 of the 4nput."]⏎    >>>odd_count(['3',"11111111"])⏎    [" |
| HumanEval_113__p3 | renamed | `odd_count` → `f` | ul social connections.⏎    ⏎    >>>odd_count(['1234567'])⏎    ["the n |
| HumanEval_113__p3 | renamed | `odd_count` → `f` | he str4ng 4 of the 4nput."]⏎    >>>odd_count(['3',"11111111"])⏎    [" |
| HumanEval_113__p4 | renamed | `odd_count` → `f` | r fraud investigation.⏎    ⏎    >>>odd_count(['1234567'])⏎    ["the n |
| HumanEval_113__p4 | renamed | `odd_count` → `f` | he str4ng 4 of the 4nput."]⏎    >>>odd_count(['3',"11111111"])⏎    [" |
| HumanEval_113__p5 | renamed | `odd_count` → `f` | ch monitored sequence.⏎    ⏎    >>>odd_count(['1234567'])⏎    ["the n |
| HumanEval_113__p5 | renamed | `odd_count` → `f` | he str4ng 4 of the 4nput."]⏎    >>>odd_count(['3',"11111111"])⏎    [" |
| HumanEval_115__p1 | kept | `grid` → `grid` |  over time. The system generates a grid where each row represent |
| HumanEval_115__p1 | kept | `grid` → `grid` | onitoring data is represented as a grid where each row correspon |
| HumanEval_115__p1 | kept | `capacity` → `capacity` | eeded (1) or not (0). The provider capacity represents how many crit |
| HumanEval_115__p2 | kept | `capacity` → `capacity` | he investigation team's processing capacity per cycle, determine the |
| HumanEval_115__p2 | kept | `capacity` → `capacity` | transaction points. The processing capacity per cycle can range from |
| HumanEval_115__p3 | kept | `capacity` → `capacity` | ed while respecting the processing capacity per batch. The solution  |
| HumanEval_115__p4 | kept | `capacity` → `capacity` | er follow-up session, with a fixed capacity limit per session. Given |
| HumanEval_115__p4 | kept | `capacity` → `capacity` | an only handle up to the specified capacity of risk factors per sess |
| HumanEval_115__p4 | kept | `capacity` → `capacity` |  exceed 100 time units. The team's capacity to handle risk factors i |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | ppointment, defined as the service capacity. When scheduling mainten |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | al servicing is allowed within the capacity limits. Given the mainte |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | ntenance matrix and service center capacity, determine the minimum n |
| HumanEval_115__p5 | kept | `capacity` → `capacity` | r readings, and the service center capacity will be between 1 and 10 |
| HumanEval_118__orig | kept | `word` → `word` | """You are given a word. Your task is to find th |
| HumanEval_118__orig | kept | `word` → `word` | sonants from the right side of the word (case sensitive).⏎    ⏎  |
| HumanEval_118__orig | renamed | `get_closest_vowel` → `f` | ish letter only.⏎⏎    Example:⏎    get_closest_vowel("yogurt") ==> "u"⏎    ge |
| HumanEval_118__orig | renamed | `get_closest_vowel` → `f` | losest_vowel("yogurt") ==> "u"⏎    get_closest_vowel("FULL") ==> "U"⏎    get_ |
| HumanEval_118__orig | renamed | `get_closest_vowel` → `f` | _closest_vowel("FULL") ==> "U"⏎    get_closest_vowel("quick") ==> ""⏎    get_ |
| HumanEval_118__orig | renamed | `get_closest_vowel` → `f` | _closest_vowel("quick") ==> ""⏎    get_closest_vowel("ab") ==> ""⏎    """ |
| HumanEval_118__p2 | kept | `word` → `word` | appears at the start or end of the word. This analysis helps in  |
| HumanEval_119__orig | renamed | `match_parens` → `f` | 'No' otherwise.⏎⏎    Examples:⏎    match_parens(['()(', ')']) == 'Yes'⏎  |
| HumanEval_119__orig | renamed | `match_parens` → `f` | _parens(['()(', ')']) == 'Yes'⏎    match_parens([')', ')']) == 'No'⏎     |
| HumanEval_120__orig | renamed | `arr` → `a` | """⏎    Given an array arr of integers and a positi |
| HumanEval_120__orig | renamed | `arr` → `a` | th k with the maximum k numbers in arr.⏎⏎    Example 1:⏎⏎       |
| HumanEval_120__orig | renamed | `arr` → `a` | r.⏎⏎    Example 1:⏎⏎        Input: arr = [-3, -4, 5], k = 3⏎    |
| HumanEval_120__orig | renamed | `arr` → `a` | 5]⏎⏎    Example 2:⏎⏎        Input: arr = [4, -4, 4], k = 2⏎     |
| HumanEval_120__orig | renamed | `arr` → `a` | 4]⏎⏎    Example 3:⏎⏎        Input: arr = [-3, 2, 1, 2, -1, -2,  |
| HumanEval_120__orig | renamed | `arr` → `a` | 0, 1000].⏎        3. 0 <= k <= len(arr)⏎    """ |
| HumanEval_120__orig | renamed | `k` → `b` | of integers and a positive integer k, return a sorted list ⏎  |
| HumanEval_120__orig | renamed | `k` → `b` | eturn a sorted list ⏎    of length k with the maximum k numbe |
| HumanEval_120__orig | renamed | `k` → `b` |  ⏎    of length k with the maximum k numbers in arr.⏎⏎    Exa |
| HumanEval_120__orig | renamed | `k` → `b` | ⏎        Input: arr = [-3, -4, 5], k = 3⏎        Output: [-4, |
| HumanEval_120__orig | renamed | `k` → `b` | ⏎⏎        Input: arr = [4, -4, 4], k = 2⏎        Output: [4,  |
| HumanEval_120__orig | renamed | `k` → `b` | t: arr = [-3, 2, 1, 2, -1, -2, 1], k = 1⏎        Output: [2]⏎ |
| HumanEval_120__orig | renamed | `k` → `b` |  of [-1000, 1000].⏎        3. 0 <= k <= len(arr)⏎    """ |
| HumanEval_120__orig | kept | `maximum` → `maximum` | ted list ⏎    of length k with the maximum k numbers in arr.⏎⏎    E |
| HumanEval_120__p1 | renamed | `k` → `b` | . The system needs to identify the k most critical cases requ |
| HumanEval_120__p1 | renamed | `k` → `b` | n these risk scores and the number k of high-priority cases t |
| HumanEval_120__p1 | renamed | `k` → `b` |  that returns a sorted list of the k highest risk scores, ena |
| HumanEval_120__p1 | renamed | `k` → `b` | 000 patient records at a time, and k will never exceed the to |
| HumanEval_120__p2 | renamed | `k` → `b` | withdrawals/expenses) and a number k representing the desired |
| HumanEval_120__p2 | renamed | `k` → `b` |  develop a system that returns the k most significant transac |
| HumanEval_120__p2 | renamed | `k` → `b` |  The number of focus transactions (k) cannot exceed the total |
| HumanEval_120__p3 | renamed | `k` → `b` | a function to extract and sort the k most impactful scores. T |
| HumanEval_120__p3 | renamed | `k` → `b` | 000 points) and a positive integer k (where k cannot exceed t |
| HumanEval_120__p3 | renamed | `k` → `b` | s) and a positive integer k (where k cannot exceed the total  |
| HumanEval_120__p3 | renamed | `k` → `b` |  number of scores), and return the k highest scores in ascend |
| HumanEval_120__p3 | renamed | `k` → `b` | acts. The resulting sorted list of k scores will be used to e |
| HumanEval_120__p4 | renamed | `k` → `b` | tal sign measurements and a number k, and returns the k most  |
| HumanEval_120__p4 | renamed | `k` → `b` | ts and a number k, and returns the k most significant reading |
| HumanEval_120__p4 | renamed | `k` → `b` | ts from the baseline. The value of k must be non-negative and |
| HumanEval_120__p5 | renamed | `k` → `b` | s mean, identify the student's top k achievements in descendi |
| HumanEval_120__p5 | renamed | `k` → `b` | scores. Your task is to return the k highest scores in sorted |
| HumanEval_120__p5 | renamed | `k` → `b` | hest scores in sorted order, where k is a non-negative intege |
| HumanEval_121__orig | renamed | `solution` → `f` |  positions.⏎    ⏎⏎    Examples⏎    solution([5, 8, 7, 1]) ==> 12⏎    |
| HumanEval_121__orig | renamed | `solution` → `f` |  solution([5, 8, 7, 1]) ==> 12⏎    solution([3, 3, 3, 3, 3]) ==> 9⏎  |
| HumanEval_121__orig | renamed | `solution` → `f` | olution([3, 3, 3, 3, 3]) ==> 9⏎    solution([30, 13, 24, 321]) ==>0⏎ |
| HumanEval_122__orig | renamed | `arr` → `a` | iven a non-empty array of integers arr and an integer k, return |
| HumanEval_122__orig | renamed | `arr` → `a` | igits from the first k elements of arr.⏎⏎    Example:⏎⏎         |
| HumanEval_122__orig | renamed | `arr` → `a` | arr.⏎⏎    Example:⏎⏎        Input: arr = [111,21,3,4000,5,6,7,8 |
| HumanEval_122__orig | renamed | `arr` → `a` |   Constraints:⏎        1. 1 <= len(arr) <= 100⏎        2. 1 <=  |
| HumanEval_122__orig | renamed | `arr` → `a` | r) <= 100⏎        2. 1 <= k <= len(arr)⏎    """ |
| HumanEval_122__orig | renamed | `k` → `b` | ray of integers arr and an integer k, return⏎    the sum of t |
| HumanEval_122__orig | renamed | `k` → `b` |  at most two digits from the first k elements of arr.⏎⏎    Ex |
| HumanEval_122__orig | renamed | `k` → `b` | : arr = [111,21,3,4000,5,6,7,8,9], k = 4⏎        Output: 24 # |
| HumanEval_122__orig | renamed | `k` → `b` | <= len(arr) <= 100⏎        2. 1 <= k <= len(arr)⏎    """ |
| HumanEval_122__p1 | renamed | `k` → `b` |  for standard cases among the next k patients in the queue. A |
| HumanEval_122__p1 | renamed | `k` → `b` | of processing times and the number k of upcoming patients to  |
| HumanEval_122__p1 | renamed | `k` → `b` |  case processing times among these k patients. The emergency  |
| HumanEval_122__p2 | renamed | `k` → `b` | icate high relevance), and a limit k for the number of top su |
| HumanEval_122__p2 | renamed | `k` → `b` | o digits or fewer) among the first k suggestions. The system  |
| HumanEval_122__p2 | renamed | `k` → `b` | of 1 to 100 engagement scores, and k must be a valid positive |
| HumanEval_122__p2 | renamed | `k` → `b` | ly relevant matches within the top k suggestions, enabling be |
| HumanEval_122__p3 | renamed | `k` → `b` | all standard-level scores from the k most recent assignments. |
| HumanEval_122__p3 | renamed | `k` → `b` | tain between 1 and 100 scores, and k will never exceed the to |
| HumanEval_123__orig | renamed | `n` → `a` | """⏎    Given a positive integer n, return a sorted list th |
| HumanEval_123__orig | renamed | `n` → `a` | s: start with any positive integer n. Then each term is obtai |
| HumanEval_123__orig | renamed | `n` → `a` | re is that no matter what value of n, the sequence will alway |
| HumanEval_123__orig | renamed | `get_odd_collatz` → `f` | asing order.⏎⏎    For example:⏎    get_odd_collatz(5) returns [1, 5] # The  |
| HumanEval_123__p2 | renamed | `n` → `a` |  Starting with an initial count of n patients during a peak h |
| HumanEval_123__p2 | renamed | `n` → `a` | kes the initial peak patient count n and returns a sorted lis |
| HumanEval_123__p3 | renamed | `n` → `a` | Given an initial difficulty rating n for a learning module, t |
| HumanEval_123__p3 | renamed | `n` → `a` | given an initial difficulty rating n, returns a sorted list o |
| HumanEval_123__p4 | renamed | `n` → `a` | of a viral challenge starting with n initial participants. In |
| HumanEval_123__p5 | renamed | `n` → `a` | tial concerning vital sign reading n, the system follows a st |
| HumanEval_124__orig | kept | `date` → `date` | a function which validates a given date string and⏎    returns T |
| HumanEval_124__orig | kept | `date` → `date` | string and⏎    returns True if the date is valid otherwise False |
| HumanEval_124__orig | kept | `date` → `date` |  is valid otherwise False.⏎    The date is valid if all of the f |
| HumanEval_124__orig | kept | `date` → `date` | ng rules are satisfied:⏎    1. The date string is not empty.⏎    |
| HumanEval_124__orig | kept | `date` → `date` | an 1 or higher than 12.⏎    4. The date should be in the format: |
| HumanEval_124__orig | renamed | `valid_date` → `f` |  mm-dd-yyyy⏎⏎    for example: ⏎    valid_date('03-11-2000') => True⏎⏎  |
| HumanEval_124__orig | renamed | `valid_date` → `f` | id_date('03-11-2000') => True⏎⏎    valid_date('15-01-2012') => False⏎⏎ |
| HumanEval_124__orig | renamed | `valid_date` → `f` | d_date('15-01-2012') => False⏎⏎    valid_date('04-0-2040') => False⏎⏎  |
| HumanEval_124__orig | renamed | `valid_date` → `f` | id_date('04-0-2040') => False⏎⏎    valid_date('06-04-2020') => True⏎⏎  |
| HumanEval_124__orig | renamed | `valid_date` → `f` | id_date('06-04-2020') => True⏎⏎    valid_date('06/04/2020') => False⏎  |
| HumanEval_124__p1 | kept | `date` → `date` | ng system, you need to implement a date validation function that |
| HumanEval_124__p1 | kept | `date` → `date` |  validation rules require that the date string must not be empty |
| HumanEval_124__p1 | kept | `date` → `date` | The month value in the transaction date must be between 1 and 12 |
| HumanEval_124__p1 | kept | `date` → `date` |  function must maintain consistent date formatting across all tr |
| HumanEval_124__p2 | kept | `date` → `date` | must verify that a given admission date string follows the hospi |
| HumanEval_124__p2 | kept | `date` → `date` | ollows the hospital's standardized date format (mm-dd-yyyy) and  |
| HumanEval_124__p2 | kept | `date` → `date` |  calendar values. For an admission date to be considered valid,  |
| HumanEval_124__p2 | kept | `date` → `date` | it must meet several criteria: the date string must not be empty |
| HumanEval_124__p2 | kept | `date` → `date` | ust fall between 1 and 12, and the date components must be separ |
| HumanEval_124__p2 | kept | `date` → `date` | hould return True if the admission date meets all validation cri |
| HumanEval_124__p3 | kept | `date` → `date` | d verify whether a given discharge date string is valid and retu |
| HumanEval_124__p3 | kept | `date` → `date` | ng is valid and return True if the date is valid, or False other |
| HumanEval_124__p3 | kept | `date` → `date` | d, or False otherwise. A discharge date is considered valid when |
| HumanEval_124__p3 | kept | `date` → `date` | all of the following criteria: the date string must not be empty |
| HumanEval_124__p3 | kept | `date` → `date` | ll between 1 and 12. The discharge date must strictly follow the |
| HumanEval_124__p3 | kept | `date` → `date` | h combinations, will result in the date being marked as invalid. |
| HumanEval_124__p4 | kept | `date` → `date` | ou need to implement a transaction date validator to identify po |
| HumanEval_124__p4 | kept | `date` → `date` | ator must examine each transaction date and return True for legi |
| HumanEval_124__p4 | kept | `date` → `date` | se for invalid ones. A transaction date is considered valid only |
| HumanEval_124__p4 | kept | `date` → `date` |  between 1 and 12. The transaction date must strictly follow the |
| HumanEval_124__p4 | kept | `date` → `date` | nations, will flag the transaction date as invalid and potential |
| HumanEval_124__p5 | kept | `date` → `date` | st verify if a submitted admission date is valid according to th |
| HumanEval_124__p5 | kept | `date` → `date` | cheduling protocols: The admission date must be provided in the  |
| HumanEval_124__p5 | kept | `date` → `date` | hould return True if the admission date meets all formatting and |
| HumanEval_125__orig | renamed | `split_words` → `f` | ... ord('z') = 25⏎    Examples⏎    split_words("Hello world!") ➞ ["Hell |
| HumanEval_125__orig | renamed | `split_words` → `f` | world!") ➞ ["Hello", "world!"]⏎    split_words("Hello,world!") ➞ ["Hell |
| HumanEval_125__orig | renamed | `split_words` → `f` | world!") ➞ ["Hello", "world!"]⏎    split_words("abcdef") == 3 ⏎    ''' |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | d only integers.⏎⏎    Examples⏎    is_sorted([5]) ➞ True⏎    is_sorte |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | ples⏎    is_sorted([5]) ➞ True⏎    is_sorted([1, 2, 3, 4, 5]) ➞ True⏎ |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | sorted([1, 2, 3, 4, 5]) ➞ True⏎    is_sorted([1, 3, 2, 4, 5]) ➞ False |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | orted([1, 3, 2, 4, 5]) ➞ False⏎    is_sorted([1, 2, 3, 4, 5, 6]) ➞ Tr |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | ted([1, 2, 3, 4, 5, 6]) ➞ True⏎    is_sorted([1, 2, 3, 4, 5, 6, 7]) ➞ |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | ([1, 2, 3, 4, 5, 6, 7]) ➞ True⏎    is_sorted([1, 3, 2, 4, 5, 6, 7]) ➞ |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | [1, 3, 2, 4, 5, 6, 7]) ➞ False⏎    is_sorted([1, 2, 2, 3, 3, 4]) ➞ Tr |
| HumanEval_126__orig | renamed | `is_sorted` → `f` | ted([1, 2, 2, 3, 3, 4]) ➞ True⏎    is_sorted([1, 2, 2, 2, 3, 4]) ➞ Fa |
| HumanEval_127__orig | kept | `intersection` → `intersection` | to determine whether the length of intersection of these two ⏎    interv |
| HumanEval_127__orig | kept | `intersection` → `intersection` | s a prime number.⏎    Example, the intersection of the intervals (1, 3), |
| HumanEval_127__orig | kept | `intersection` → `intersection` | e number.⏎    If the length of the intersection is a prime number, retur |
| HumanEval_127__orig | renamed | `intersection` → `f` | ⏎⏎⏎    [input/output] samples:⏎    intersection((1, 2), (2, 3)) ==> "NO" |
| HumanEval_127__orig | renamed | `intersection` → `f` | ction((1, 2), (2, 3)) ==> "NO"⏎    intersection((-1, 1), (0, 4)) ==> "NO |
| HumanEval_127__orig | renamed | `intersection` → `f` | tion((-1, 1), (0, 4)) ==> "NO"⏎    intersection((-3, -1), (-5, 5)) ==> " |
| HumanEval_129__orig | kept | `grid` → `grid` | """⏎    Given a grid with N rows and N column |
| HumanEval_129__orig | kept | `grid` → `grid` | e integer k, ⏎    each cell of the grid contains a value. Every  |
| HumanEval_129__orig | kept | `grid` → `grid` | s exactly once on the cells of the grid.⏎⏎    You have to find t |
| HumanEval_129__orig | kept | `grid` → `grid` | he minimum path of length k in the grid. You can start⏎    from  |
| HumanEval_129__orig | kept | `grid` → `grid` | stinct).⏎    You CANNOT go off the grid.⏎    A path A (of length |
| HumanEval_129__orig | renamed | `grid` → `a` | gh.⏎⏎    Examples:⏎⏎        Input: grid = [ [1,2,3], [4,5,6], [7 |
| HumanEval_129__orig | renamed | `grid` → `a` |  Output: [1, 2, 1]⏎⏎        Input: grid = [ [5,9,3], [4,1,6], [7 |
| HumanEval_129__orig | renamed | `k` → `b` | ns (N >= 2) and a positive integer k, ⏎    each cell of the g |
| HumanEval_129__orig | renamed | `k` → `b` | to find the minimum path of length k in the grid. You can sta |
| HumanEval_129__orig | renamed | `k` → `b` |  Please note that a path of length k means visiting exactly k |
| HumanEval_129__orig | renamed | `k` → `b` | of length k means visiting exactly k cells (not⏎    necessari |
| HumanEval_129__orig | renamed | `k` → `b` |  the grid.⏎    A path A (of length k) is considered less than |
| HumanEval_129__orig | renamed | `k` → `b` | ered less than a path B (of length k) if⏎    after making the |
| HumanEval_129__orig | renamed | `k` → `b` | xist an integer index i (1 <= i <= k)⏎    such that lst_A[i]  |
| HumanEval_129__orig | renamed | `k` → `b` | id = [ [1,2,3], [4,5,6], [7,8,9]], k = 3⏎        Output: [1,  |
| HumanEval_129__orig | renamed | `k` → `b` | id = [ [5,9,3], [4,1,6], [7,8,2]], k = 1⏎        Output: [1]⏎ |
| HumanEval_129__p1 | renamed | `k` → `b` | arning pathway that covers exactly k activities, where k is a |
| HumanEval_129__p1 | renamed | `k` → `b` | covers exactly k activities, where k is a specified number of |
| HumanEval_129__p1 | renamed | `k` → `b` |  learning pathways of equal length k, the pathway with the lo |
| HumanEval_129__p2 | kept | `grid` → `grid` | connected concepts (moving off the grid), and the path may revis |
| HumanEval_129__p2 | renamed | `k` → `b` |  learning path that covers exactly k concepts for a student,  |
| HumanEval_129__p2 | renamed | `k` → `b` | accessible learning path of length k. Students cannot skip to |
| HumanEval_129__p3 | renamed | `k` → `b` | riate learning sequence of exactly k milestones that minimize |
| HumanEval_129__p3 | renamed | `k` → `b` | rning sequences of the same length k, the sequence with earli |
| HumanEval_129__p3 | renamed | `k` → `b` | ine the unique optimal sequence of k milestones that best sup |
| HumanEval_129__p4 | renamed | `k` → `b` | rformance trend pattern of exactly k checkpoints that require |
| HumanEval_129__p4 | renamed | `k` → `b` | st concerning performance trend of k checkpoints that could i |
| HumanEval_129__p5 | kept | `grid` → `grid` | o optimize driver routes through a grid of N x N zones (where N  |
| HumanEval_129__p5 | renamed | `k` → `b` | fficient route that covers exactly k zones, where k represent |
| HumanEval_129__p5 | renamed | `k` → `b` | that covers exactly k zones, where k represents the optimal n |
| HumanEval_129__p5 | renamed | `k` → `b` | different possible paths of length k. When comparing two pote |
| HumanEval_129__p5 | renamed | `k` → `b` | ven that multiple routes of length k are possible, you must f |
| HumanEval_130__orig | renamed | `n` → `a` | recurrence:⏎    tri(1) = 3⏎    tri(n) = 1 + n / 2, if n is ev |
| HumanEval_130__orig | renamed | `n` → `a` | e:⏎    tri(1) = 3⏎    tri(n) = 1 + n / 2, if n is even.⏎    t |
| HumanEval_130__orig | renamed | `n` → `a` | (1) = 3⏎    tri(n) = 1 + n / 2, if n is even.⏎    tri(n) =  t |
| HumanEval_130__orig | renamed | `n` → `a` | = 1 + n / 2, if n is even.⏎    tri(n) =  tri(n - 1) + tri(n - |
| HumanEval_130__orig | renamed | `n` → `a` | 2, if n is even.⏎    tri(n) =  tri(n - 1) + tri(n - 2) + tri( |
| HumanEval_130__orig | renamed | `n` → `a` | en.⏎    tri(n) =  tri(n - 1) + tri(n - 2) + tri(n + 1), if n  |
| HumanEval_130__orig | renamed | `n` → `a` | ) =  tri(n - 1) + tri(n - 2) + tri(n + 1), if n is odd.⏎    F |
| HumanEval_130__orig | renamed | `n` → `a` | - 1) + tri(n - 2) + tri(n + 1), if n is odd.⏎    For example: |
| HumanEval_130__orig | renamed | `n` → `a` | iven a non-negative integer number n, you have to a return a  |
| HumanEval_130__orig | renamed | `n` → `a` |  a return a list of the ⏎    first n + 1 numbers of the Tribo |
| HumanEval_130__orig | renamed | `tri` → `f` |  is defined by the recurrence:⏎    tri(1) = 3⏎    tri(n) = 1 +  |
| HumanEval_130__orig | renamed | `tri` → `f` | the recurrence:⏎    tri(1) = 3⏎    tri(n) = 1 + n / 2, if n is  |
| HumanEval_130__orig | renamed | `tri` → `f` | (n) = 1 + n / 2, if n is even.⏎    tri(n) =  tri(n - 1) + tri(n |
| HumanEval_130__orig | renamed | `tri` → `f` | n / 2, if n is even.⏎    tri(n) =  tri(n - 1) + tri(n - 2) + tr |
| HumanEval_130__orig | renamed | `tri` → `f` | s even.⏎    tri(n) =  tri(n - 1) + tri(n - 2) + tri(n + 1), if  |
| HumanEval_130__orig | renamed | `tri` → `f` | ri(n) =  tri(n - 1) + tri(n - 2) + tri(n + 1), if n is odd.⏎    |
| HumanEval_130__orig | renamed | `tri` → `f` |  if n is odd.⏎    For example:⏎    tri(2) = 1 + (2 / 2) = 2⏎    |
| HumanEval_130__orig | renamed | `tri` → `f` | :⏎    tri(2) = 1 + (2 / 2) = 2⏎    tri(4) = 3⏎    tri(3) = tri( |
| HumanEval_130__orig | renamed | `tri` → `f` | 1 + (2 / 2) = 2⏎    tri(4) = 3⏎    tri(3) = tri(2) + tri(1) + t |
| HumanEval_130__orig | renamed | `tri` → `f` | 2) = 2⏎    tri(4) = 3⏎    tri(3) = tri(2) + tri(1) + tri(4)⏎    |
| HumanEval_130__orig | renamed | `tri` → `f` |   tri(4) = 3⏎    tri(3) = tri(2) + tri(1) + tri(4)⏎           = |
| HumanEval_130__orig | renamed | `tri` → `f` | = 3⏎    tri(3) = tri(2) + tri(1) + tri(4)⏎           = 2 + 3 +  |
| HumanEval_130__orig | renamed | `tri` → `f` | onacci sequence.⏎    Examples:⏎    tri(3) = [1, 3, 2, 8]⏎    "" |
| HumanEval_130__p1 | renamed | `n` → `a` | s). Given a number of measurements n needed for analysis, dev |
| HumanEval_130__p1 | renamed | `n` → `a` | eturns a list containing the first n + 1 values in the VitalT |
| HumanEval_130__p2 | renamed | `n` → `a` | ics. Given a number of checkpoints n, the system needs to gen |
| HumanEval_130__p2 | renamed | `n` → `a` | nerate a list containing the first n + 1 risk scores of the T |
| HumanEval_130__p2 | renamed | `n` → `a` | tical properties as: TR(1) = 3, TR(n) = 1 + n/2 for even n, a |
| HumanEval_130__p2 | renamed | `n` → `a` | perties as: TR(1) = 3, TR(n) = 1 + n/2 for even n, and TR(n)  |
| HumanEval_130__p2 | renamed | `n` → `a` | R(1) = 3, TR(n) = 1 + n/2 for even n, and TR(n) = TR(n-1) + T |
| HumanEval_130__p2 | renamed | `n` → `a` | TR(n) = 1 + n/2 for even n, and TR(n) = TR(n-1) + TR(n-2) + T |
| HumanEval_130__p2 | renamed | `n` → `a` | 1 + n/2 for even n, and TR(n) = TR(n-1) + TR(n-2) + TR(n+1) f |
| HumanEval_130__p2 | renamed | `n` → `a` | r even n, and TR(n) = TR(n-1) + TR(n-2) + TR(n+1) for odd n.⏎ |
| HumanEval_130__p2 | renamed | `n` → `a` | and TR(n) = TR(n-1) + TR(n-2) + TR(n+1) for odd n.⏎    ⏎⏎     |
| HumanEval_130__p2 | renamed | `n` → `a` | R(n-1) + TR(n-2) + TR(n+1) for odd n.⏎    ⏎⏎    """ |
| HumanEval_130__p3 | renamed | `n` → `a` | n $8. Given a number of time slots n, develop a system that r |
| HumanEval_130__p3 | renamed | `n` → `a` | turns a list of parking prices for n+1 consecutive hours foll |
| HumanEval_130__p4 | renamed | `n` → `a` | es. For any given reading position n, if n=1, the baseline va |
| HumanEval_130__p4 | renamed | `n` → `a` | r any given reading position n, if n=1, the baseline value is |
| HumanEval_130__p4 | renamed | `n` → `a` | f n=1, the baseline value is 3; if n is even, the value is ca |
| HumanEval_130__p4 | renamed | `n` → `a` | us half of the position number; if n is odd, the value combin |
| HumanEval_130__p4 | renamed | `n` → `a` | number of consecutive measurements n, the system needs to gen |
| HumanEval_130__p4 | renamed | `n` → `a` | ed trend values from position 0 to n, helping medical staff a |
| HumanEval_130__p5 | renamed | `n` → `a` | . Given a number of time intervals n, create a sequence of co |
| HumanEval_130__p5 | renamed | `n` → `a` | f congestion level predictions for n+1 intervals to optimize  |
| HumanEval_130__p5 | renamed | `n` → `a` | elivery schedules. For example, if n=3, the sequence would sh |
| HumanEval_131__orig | renamed | `n` → `a` | """Given a positive integer n, return the product of t |
| HumanEval_131__orig | kept | `digits` → `digits` | r n, return the product of the odd digits.⏎    Return 0 if all dig |
| HumanEval_131__orig | kept | `digits` → `digits` | he odd digits.⏎    Return 0 if all digits are even.⏎    For exampl |
| HumanEval_131__orig | renamed | `digits` → `f` | its are even.⏎    For example:⏎    digits(1)  == 1⏎    digits(4)   |
| HumanEval_131__orig | renamed | `digits` → `f` | r example:⏎    digits(1)  == 1⏎    digits(4)  == 0⏎    digits(235) |
| HumanEval_131__orig | renamed | `digits` → `f` | s(1)  == 1⏎    digits(4)  == 0⏎    digits(235) == 15⏎    """ |
| HumanEval_131__p1 | kept | `digits` → `digits` | ions by finding the product of odd digits in the score. Active int |
| HumanEval_131__p1 | kept | `digits` → `digits` | nteractions are represented by odd digits in the score, while pass |
| HumanEval_131__p1 | kept | `digits` → `digits` | teractions are represented by even digits. Return 0 if the user on |
| HumanEval_131__p2 | kept | `digits` → `digits` | , calculate the product of all odd digits within the number to gen |
| HumanEval_131__p2 | kept | `digits` → `digits` |  security validation score. If all digits in the transaction ID ar |
| HumanEval_131__p3 | kept | `digits` → `digits` | core by finding the product of all digits representing active ingr |
| HumanEval_131__p3 | kept | `digits` → `digits` | presenting active ingredients (odd digits) in the identifier. Acti |
| HumanEval_131__p3 | kept | `digits` → `digits` | ingredients are represented by odd digits, while inactive ingredie |
| HumanEval_131__p3 | kept | `digits` → `digits` | ngredients are represented by even digits. Return 0 if the medicat |
| HumanEval_131__p3 | kept | `digits` → `digits` | ns only inactive ingredients (even digits), as no drug interaction |
| HumanEval_131__p4 | kept | `digits` → `digits` | and returns the product of all odd digits within that number. If t |
| HumanEval_131__p4 | kept | `digits` → `digits` | student's response contains no odd digits, return 0 to indicate a  |
| HumanEval_131__p4 | kept | `digits` → `digits` | to indicate a pattern of even-only digits. This analysis will help |
| HumanEval_131__p4 | kept | `digits` → `digits` | sfully recognize and work with odd digits in multi-digit numbers.⏎ |
| HumanEval_131__p5 | kept | `digits` → `digits` |  by finding the product of all odd digits in its identifier, where |
| HumanEval_131__p5 | kept | `digits` → `digits` | igits in its identifier, where odd digits represent high-priority  |
| HumanEval_131__p5 | kept | `digits` → `digits` | oute identifier contains only even digits, return 0 to indicate it |
| HumanEval_133__orig | renamed | `lst` → `a` | ling) first.⏎    Examples:⏎    For lst = [1,2,3] the output sho |
| HumanEval_133__orig | renamed | `lst` → `a` | 3] the output should be 14⏎    For lst = [1,4,9] the output sho |
| HumanEval_133__orig | renamed | `lst` → `a` | 9] the output should be 98⏎    For lst = [1,3,5,7] the output s |
| HumanEval_133__orig | renamed | `lst` → `a` | 7] the output should be 84⏎    For lst = [1.4,4.2,0] the output |
| HumanEval_133__orig | renamed | `lst` → `a` | 0] the output should be 29⏎    For lst = [-2.4,1,1] the output  |
| HumanEval_134__orig | renamed | `check_if_last_char_is_a_letter` → `f` | rated by space.⏎⏎    Examples:⏎    check_if_last_char_is_a_letter("apple pie") ➞ False⏎    |
| HumanEval_134__orig | renamed | `check_if_last_char_is_a_letter` → `f` | _a_letter("apple pie") ➞ False⏎    check_if_last_char_is_a_letter("apple pi e") ➞ True⏎    |
| HumanEval_134__orig | renamed | `check_if_last_char_is_a_letter` → `f` | _a_letter("apple pi e") ➞ True⏎    check_if_last_char_is_a_letter("apple pi e ") ➞ False⏎  |
| HumanEval_134__orig | renamed | `check_if_last_char_is_a_letter` → `f` | _letter("apple pi e ") ➞ False⏎    check_if_last_char_is_a_letter("") ➞ False ⏎    ''' |
| HumanEval_135__orig | renamed | `can_arrange` → `f` | plicate values.⏎⏎    Examples:⏎    can_arrange([1,2,4,3,5]) = 3⏎    can |
| HumanEval_135__orig | renamed | `can_arrange` → `f` |   can_arrange([1,2,4,3,5]) = 3⏎    can_arrange([1,2,3]) = -1⏎    """ |
| HumanEval_137__orig | renamed | `compare_one` → `f` | loating point might be . or ,⏎⏎    compare_one(1, 2.5) ➞ 2.5⏎    compar |
| HumanEval_137__orig | renamed | `compare_one` → `f` | ⏎    compare_one(1, 2.5) ➞ 2.5⏎    compare_one(1, "2,3") ➞ "2,3"⏎    co |
| HumanEval_137__orig | renamed | `compare_one` → `f` |  compare_one(1, "2,3") ➞ "2,3"⏎    compare_one("5,1", "6") ➞ "6"⏎    co |
| HumanEval_137__orig | renamed | `compare_one` → `f` |  compare_one("5,1", "6") ➞ "6"⏎    compare_one("1", 1) ➞ None⏎    """ |
| HumanEval_138__orig | renamed | `n` → `a` | "Evaluate whether the given number n can be written as the su |
| HumanEval_138__orig | renamed | `is_equal_to_sum_even` → `f` | itive even numbers⏎    Example⏎    is_equal_to_sum_even(4) == False⏎    is_equal |
| HumanEval_138__orig | renamed | `is_equal_to_sum_even` → `f` | _equal_to_sum_even(4) == False⏎    is_equal_to_sum_even(6) == False⏎    is_equal |
| HumanEval_138__orig | renamed | `is_equal_to_sum_even` → `f` | _equal_to_sum_even(6) == False⏎    is_equal_to_sum_even(8) == True⏎    """ |
| HumanEval_138__p4 | renamed | `n` → `a` | s total maintenance requirement of n weeks can be distributed |
| HumanEval_139__orig | renamed | `n` → `a` | efined as:⏎    brazilian_factorial(n) = n! * (n-1)! * (n-2)!  |
| HumanEval_139__orig | renamed | `n` → `a` | d as:⏎    brazilian_factorial(n) = n! * (n-1)! * (n-2)! * ... |
| HumanEval_139__orig | renamed | `n` → `a` |     brazilian_factorial(n) = n! * (n-1)! * (n-2)! * ... * 1!⏎ |
| HumanEval_139__orig | renamed | `n` → `a` | lian_factorial(n) = n! * (n-1)! * (n-2)! * ... * 1!⏎    where |
| HumanEval_139__orig | renamed | `n` → `a` | -1)! * (n-2)! * ... * 1!⏎    where n > 0⏎⏎    For example:⏎   |
| HumanEval_139__orig | renamed | `special_factorial` → `f` | re n > 0⏎⏎    For example:⏎    >>> special_factorial(4)⏎    288⏎⏎    The func |
| HumanEval_139__p1 | renamed | `n` → `a` | ed by multiplying the factorial of n with the factorial of ea |
| HumanEval_139__p1 | renamed | `special_factorial` → `f` |  their delivery fleet.⏎    ⏎    >>>special_factorial(4)⏎    288⏎    """ |
| HumanEval_139__p2 | renamed | `n` → `a` | r a given number of parking zones (n), the system needs to ca |
| HumanEval_139__p2 | renamed | `n` → `a` | ctorials of all integers from 1 to n: zone_factorial(n) = n!  |
| HumanEval_139__p2 | renamed | `n` → `a` | tegers from 1 to n: zone_factorial(n) = n! * (n-1)! * (n-2)!  |
| HumanEval_139__p2 | renamed | `n` → `a` | s from 1 to n: zone_factorial(n) = n! * (n-1)! * (n-2)! * ... |
| HumanEval_139__p2 | renamed | `n` → `a` |  1 to n: zone_factorial(n) = n! * (n-1)! * (n-2)! * ... * 1!, |
| HumanEval_139__p2 | renamed | `n` → `a` | zone_factorial(n) = n! * (n-1)! * (n-2)! * ... * 1!, where n  |
| HumanEval_139__p2 | renamed | `n` → `a` |  (n-1)! * (n-2)! * ... * 1!, where n represents the number of |
| HumanEval_139__p2 | renamed | `n` → `a` | patterns. Given a positive integer n representing the number  |
| HumanEval_139__p2 | renamed | `special_factorial` → `f` | ace allocation system.⏎    ⏎    >>>special_factorial(4)⏎    288⏎    """ |
| HumanEval_139__p3 | renamed | `n` → `a` | ient no-shows. Given a sequence of n consecutive appointment  |
| HumanEval_139__p3 | renamed | `n` → `a` | wn to a single slot. For each slot n, the system must calcula |
| HumanEval_139__p3 | renamed | `n` → `a` |  slot n, the system must calculate n! * (n-1)! * (n-2)! * ... |
| HumanEval_139__p3 | renamed | `n` → `a` | n, the system must calculate n! * (n-1)! * (n-2)! * ... * 1!, |
| HumanEval_139__p3 | renamed | `n` → `a` | stem must calculate n! * (n-1)! * (n-2)! * ... * 1!, where n  |
| HumanEval_139__p3 | renamed | `n` → `a` |  (n-1)! * (n-2)! * ... * 1!, where n represents the number of |
| HumanEval_139__p3 | renamed | `special_factorial` → `f` | s multiple time slots.⏎    ⏎    >>>special_factorial(4)⏎    288⏎    """ |
| HumanEval_139__p4 | renamed | `n` → `a` | n measurements. The risk score for n measurements is calculat |
| HumanEval_139__p4 | renamed | `n` → `a` |  combinations of measurements from n down to 1, where each fa |
| HumanEval_139__p4 | renamed | `special_factorial` → `f` | e immediate attention.⏎    ⏎    >>>special_factorial(4)⏎    288⏎    """ |
| HumanEval_139__p5 | renamed | `n` → `a` | or a given module complexity level n, the system must determi |
| HumanEval_139__p5 | renamed | `n` → `a` | he factorial of the current level (n!) with the factorial of  |
| HumanEval_139__p5 | renamed | `n` → `a` | ceding level down to 1 (including (n-1)!, (n-2)!, ..., 1!). T |
| HumanEval_139__p5 | renamed | `n` → `a` | evel down to 1 (including (n-1)!, (n-2)!, ..., 1!). The resul |
| HumanEval_139__p5 | renamed | `special_factorial` → `f` | rior knowledge levels.⏎    ⏎    >>>special_factorial(4)⏎    288⏎    """ |
| HumanEval_140__orig | renamed | `text` → `a` | """⏎    Given a string text, replace all spaces in i |
| HumanEval_140__orig | renamed | `fix_spaces` → `f` | onsecutive spaces with - ⏎    ⏎    fix_spaces("Example") == "Example"⏎ |
| HumanEval_140__orig | renamed | `fix_spaces` → `f` | spaces("Example") == "Example"⏎    fix_spaces("Example 1") == "Example |
| HumanEval_140__orig | renamed | `fix_spaces` → `f` | es("Example 1") == "Example_1"⏎    fix_spaces(" Example 2") == "_Examp |
| HumanEval_140__orig | renamed | `fix_spaces` → `f` | (" Example 2") == "_Example_2"⏎    fix_spaces(" Example   3") == "_Exa |
| HumanEval_140__p2 | kept | `text` → `text` | """⏎    Given a user's profile text, convert all single spac |
| HumanEval_140__p5 | kept | `text` → `text` | Given a student's essay submission text, standardize all single  |
| HumanEval_141__orig | renamed | `file_name_check` → `f` | ', 'exe', 'dll']⏎    Examples:⏎    file_name_check("example.txt") # => 'Yes |
| HumanEval_141__orig | renamed | `file_name_check` → `f` | heck("example.txt") # => 'Yes'⏎    file_name_check("1example.dll") # => 'No |
| HumanEval_142__orig | renamed | `lst` → `a` | tries. ⏎    ⏎    Examples:⏎    For lst = [1,2,3] the output sho |
| HumanEval_142__orig | renamed | `lst` → `a` | ,3] the output should be 6⏎    For lst = []  the output should  |
| HumanEval_142__orig | renamed | `lst` → `a` | []  the output should be 0⏎    For lst = [-1,-5,2,-1,-5]  the o |
| HumanEval_143__orig | kept | `sentence` → `sentence` |  are given a string representing a sentence,⏎    the sentence contai |
| HumanEval_143__orig | kept | `sentence` → `sentence` | g representing a sentence,⏎    the sentence contains some words sepa |
| HumanEval_143__orig | kept | `sentence` → `sentence` | ntains the words from the original sentence,⏎    whose lengths are p |
| HumanEval_143__orig | renamed | `sentence` → `a` | ne.⏎⏎    Example 1:⏎        Input: sentence = "This is a test"⏎      |
| HumanEval_143__orig | renamed | `sentence` → `a` | is"⏎⏎    Example 2:⏎        Input: sentence = "lets go for swimming" |
| HumanEval_143__orig | renamed | `sentence` → `a` |    Constraints:⏎        * 1 <= len(sentence) <= 100⏎        * senten |
| HumanEval_143__orig | renamed | `sentence` → `a` |  <= len(sentence) <= 100⏎        * sentence contains only letters⏎   |
| HumanEval_143__p4 | kept | `sentence` → `sentence` | inal sequence in the text. Given a sentence from a student's essay c |
| HumanEval_143__p4 | kept | `sentence` → `sentence` | y letters and spaces, create a new sentence containing only those wo |
| HumanEval_144__orig | renamed | `x` → `e` | t will simplify the expression⏎    x * n. The function return |
| HumanEval_144__orig | renamed | `x` → `e` |  * n. The function returns True if x * n evaluates to a whole |
| HumanEval_144__orig | renamed | `x` → `e` | mber and False⏎    otherwise. Both x and n, are string repres |
| HumanEval_144__orig | renamed | `x` → `e` |  numbers.⏎⏎    You can assume that x, and n are valid fractio |
| HumanEval_144__orig | renamed | `n` → `g` | ll simplify the expression⏎    x * n. The function returns Tr |
| HumanEval_144__orig | renamed | `n` → `g` | . The function returns True if x * n evaluates to a whole num |
| HumanEval_144__orig | renamed | `n` → `g` | nd False⏎    otherwise. Both x and n, are string representati |
| HumanEval_144__orig | renamed | `n` → `g` | s.⏎⏎    You can assume that x, and n are valid fractions, and |
| HumanEval_144__orig | kept | `simplify` → `simplify` |  to implement a function that will simplify the expression⏎    x * n |
| HumanEval_144__orig | renamed | `simplify` → `f` | not have zero as denominator.⏎⏎    simplify("1/5", "5/1") = True⏎    |
| HumanEval_144__orig | renamed | `simplify` → `f` |  simplify("1/5", "5/1") = True⏎    simplify("1/6", "2/1") = False⏎   |
| HumanEval_144__orig | renamed | `simplify` → `f` | simplify("1/6", "2/1") = False⏎    simplify("7/10", "10/2") = False⏎ |
| HumanEval_146__orig | renamed | `specialFilter` → `f` |  3, 5, 7, 9).⏎    For example:⏎    specialFilter([15, -73, 14, -15]) => 1 |
| HumanEval_146__orig | renamed | `specialFilter` → `f` | lter([15, -73, 14, -15]) => 1 ⏎    specialFilter([33, -2, -3, 45, 21, 109 |
| HumanEval_147__orig | renamed | `n` → `a` |   You are given a positive integer n. You have to create an i |
| HumanEval_147__orig | renamed | `n` → `a` | reate an integer array a of length n.⏎        For each i (1 ≤ |
| HumanEval_147__orig | renamed | `n` → `a` | gth n.⏎        For each i (1 ≤ i ≤ n), the value of a[i] = i  |
| HumanEval_147__orig | renamed | `n` → `a` | f 3.⏎⏎    Example :⏎        Input: n = 5⏎        Output: 1⏎   |
| HumanEval_147__p1 | renamed | `n` → `a` | em, you need to analyze a batch of n loan applications using  |
| HumanEval_147__p1 | renamed | `n` → `a` | n the bank's risk portfolio. Given n applications, you must d |
| HumanEval_147__p2 | renamed | `n` → `a` | ersonalized curriculum path. Given n learning modules, each m |
| HumanEval_147__p3 | renamed | `n` → `a` | ds to evaluate credit scores using n different scoring compon |
| HumanEval_147__p3 | renamed | `n` → `a` | n the number of scoring components n, determine how many vali |
| HumanEval_147__p4 | renamed | `n` → `a` | chedule preventive maintenance for n transit vehicles. Each v |
| HumanEval_147__p4 | renamed | `n` → `a` | distribution. Given the fleet size n, determine how many poss |
| HumanEval_147__p5 | renamed | `n` → `a` | k scoring system. Given a total of n students in the analysis |
| HumanEval_148__orig | renamed | `planet1` → `a` |  takes two planet names as strings planet1 and planet2. ⏎    The fu |
| HumanEval_148__orig | renamed | `planet1` → `a` |  ⏎    located between the orbit of planet1 and the orbit of planet2 |
| HumanEval_148__orig | renamed | `planet1` → `a` | on should return an empty tuple if planet1 or planet2⏎    are not c |
| HumanEval_148__orig | renamed | `planet2` → `b` | lanet names as strings planet1 and planet2. ⏎    The function shoul |
| HumanEval_148__orig | renamed | `planet2` → `b` |  orbit of planet1 and the orbit of planet2, sorted by ⏎    the prox |
| HumanEval_148__orig | renamed | `planet2` → `b` | eturn an empty tuple if planet1 or planet2⏎    are not correct plan |
| HumanEval_148__orig | renamed | `bf` → `f` | ct planet names. ⏎    Examples⏎    bf("Jupiter", "Neptune") == |
| HumanEval_148__orig | renamed | `bf` → `f` | une") ==> ("Saturn", "Uranus")⏎    bf("Earth", "Mercury") ==>  |
| HumanEval_148__orig | renamed | `bf` → `f` | rth", "Mercury") ==> ("Venus")⏎    bf("Mercury", "Uranus") ==> |
| HumanEval_151__orig | renamed | `double_the_difference` → `f` | negative or not integers.⏎    ⏎    double_the_difference([1, 3, 2, 0]) == 1 + 9 + |
| HumanEval_151__orig | renamed | `double_the_difference` → `f` | , 2, 0]) == 1 + 9 + 0 + 0 = 10⏎    double_the_difference([-1, -2, 0]) == 0⏎    do |
| HumanEval_151__orig | renamed | `double_the_difference` → `f` | e_difference([-1, -2, 0]) == 0⏎    double_the_difference([9, -2]) == 81⏎    doubl |
| HumanEval_151__orig | renamed | `double_the_difference` → `f` | _the_difference([9, -2]) == 81⏎    double_the_difference([0]) == 0  ⏎   ⏎    If t |
| HumanEval_152__orig | kept | `guess` → `guess` | e length denoting how far off each guess was. If they have guesse |
| HumanEval_152__orig | kept | `guess` → `guess` | he absolute difference between the guess and the score.⏎    ⏎     |
| HumanEval_152__orig | renamed | `compare` → `f` | score.⏎    ⏎    ⏎    example:⏎⏎    compare([1,2,3,4,5,1],[1,2,3,4,2 |
| HumanEval_152__orig | renamed | `compare` → `f` | ,2,3,4,2,-2]) -> [0,0,0,0,3,3]⏎    compare([0,5,0,0,0,4],[4,1,1,0,0 |
| HumanEval_152__p5 | kept | `compare` → `compare` | f-assessment abilities, we need to compare their predicted scores w |
| HumanEval_153__orig | kept | `extensions` → `extensions` | f a class (a string) and a list of extensions.⏎    The extensions are  |
| HumanEval_153__orig | kept | `extensions` → `extensions` |  and a list of extensions.⏎    The extensions are to be used to load a |
| HumanEval_153__orig | kept | `extensions` → `extensions` | Name.⏎    If there are two or more extensions with the same strength,  |
| HumanEval_153__orig | kept | `extensions` → `extensions` | as the class and a list of the⏎    extensions: ['SErviNGSliCes', 'Chee |
| HumanEval_153__orig | renamed | `Strongest_Extension` → `f` | ength is -1).⏎    Example:⏎    for Strongest_Extension('my_class', ['AA', 'Be', |
| HumanEval_153__p3 | kept | `extensions` → `extensions` |  list of available learning module extensions. Each extension's educat |
| HumanEval_153__p3 | kept | `extensions` → `extensions` | ect.ExtensionModule. When multiple extensions share the highest intens |
| HumanEval_153__p3 | kept | `extensions` → `extensions` | is "Mathematics" and the available extensions are ['ALGebra', 'GEOMETR |
| HumanEval_153__p5 | kept | `extensions` → `extensions` | tion module and a list of security extensions, you need to determine w |
| HumanEval_153__p5 | kept | `extensions` → `extensions` | TransactionAnalyzer' and available extensions like ['GeographicAnalysi |
| HumanEval_153__p5 | kept | `extensions` → `extensions` | ete security pipeline. If multiple extensions have equal strength, sel |
| HumanEval_155__orig | renamed | `even_odd_count` → `f` | spectively.⏎⏎     Example:⏎        even_odd_count(-12) ==> (1, 1)⏎         |
| HumanEval_155__orig | renamed | `even_odd_count` → `f` | _odd_count(-12) ==> (1, 1)⏎        even_odd_count(123) ==> (1, 2)⏎    """ |
| HumanEval_156__orig | renamed | `int_to_mini_roman` → `f` | num <= 1000⏎⏎    Examples:⏎    >>> int_to_mini_roman(19) == 'xix'⏎    >>> int |
| HumanEval_156__orig | renamed | `int_to_mini_roman` → `f` | to_mini_roman(19) == 'xix'⏎    >>> int_to_mini_roman(152) == 'clii'⏎    >>> i |
| HumanEval_156__orig | renamed | `int_to_mini_roman` → `f` | _mini_roman(152) == 'clii'⏎    >>> int_to_mini_roman(426) == 'cdxxvi'⏎    """ |
| HumanEval_156__p1 | kept | `number` → `number` | chievement level (represented as a number from 1 to 1000) into its |
| HumanEval_156__p4 | kept | `number` → `number` | tyle progress dashboard. The level number must be between 1 and 10 |
| HumanEval_157__orig | renamed | `right_angle_triangle` → `f` | r ⏎    90 degree.⏎    Example:⏎    right_angle_triangle(3, 4, 5) == True⏎    rig |
| HumanEval_157__orig | renamed | `right_angle_triangle` → `f` | ngle_triangle(3, 4, 5) == True⏎    right_angle_triangle(1, 2, 3) == False⏎    '' |
| HumanEval_160__orig | renamed | `operator` → `a` | """⏎    Given two lists operator, and operand. The first  |
| HumanEval_160__orig | renamed | `operator` → `a` | ntiation ( ** ) ⏎⏎    Example:⏎    operator['+', '*', '-']⏎    array |
| HumanEval_160__orig | renamed | `operator` → `a` | 9⏎⏎    Note:⏎        The length of operator list is equal to the len |
| HumanEval_160__orig | kept | `operator` → `operator` |     Operator list has at least one operator, and operand list has at |
| HumanEval_160__orig | renamed | `operand` → `b` | ⏎    Given two lists operator, and operand. The first list has basi |
| HumanEval_160__orig | renamed | `operand` → `b` | tor list is equal to the length of operand list minus one.⏎         |
| HumanEval_160__orig | renamed | `operand` → `b` | ist has at least one operator, and operand list has at least two op |
| HumanEval_160__orig | renamed | `Operator` → `a` |  of non-negative integers.⏎        Operator list has at least one op |
| HumanEval_160__orig | renamed | `Operand` → `b` | of operand list minus one.⏎        Operand is a list of of non-nega |
| HumanEval_160__p1 | kept | `operator` → `operator` |  than the base_rates list, as each operator connects two consecutive |
| HumanEval_161__orig | renamed | `s` → `a` | """You are given a string s.⏎    if s[i] is a letter |
| HumanEval_161__orig | renamed | `s` → `a` | ""You are given a string s.⏎    if s[i] is a letter, reverse  |
| HumanEval_161__orig | renamed | `solve` → `f` |  resulted string.⏎    Examples⏎    solve("1234") = "4321"⏎    sol |
| HumanEval_161__orig | renamed | `solve` → `f` | les⏎    solve("1234") = "4321"⏎    solve("ab") = "AB"⏎    solve(" |
| HumanEval_161__orig | renamed | `solve` → `f` |  "4321"⏎    solve("ab") = "AB"⏎    solve("#a@C") = "#A@c"⏎    """ |
| HumanEval_163__orig | renamed | `generate_integers` → `f` | nding order.⏎⏎    For example:⏎    generate_integers(2, 8) => [2, 4, 6, 8]⏎   |
| HumanEval_163__orig | renamed | `generate_integers` → `f` | integers(2, 8) => [2, 4, 6, 8]⏎    generate_integers(8, 2) => [2, 4, 6, 8]⏎   |
| HumanEval_163__orig | renamed | `generate_integers` → `f` | integers(8, 2) => [2, 4, 6, 8]⏎    generate_integers(10, 14) => []⏎    """ |
