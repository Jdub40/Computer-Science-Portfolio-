BEGIN {
    FS = ","
}
{
    for (i = 1; i <= 5; i++) {
        gsub(/^ +| +$/, "", $i)
        gsub(/^"|"$/, "", $i)
        gsub(/^ +| +$/, "", $i)
    }

    date = substr($2, 1, 10)
    time = substr($2, 12)
    record = $1 "," $2 "," $3 "," $4 "," $5

    total++
    problems[$3]++
    divisions[$5]++

    if (!(date in firstTime) || time < firstTime[date]) {
        firstTime[date] = time
        firstCall[date] = record
    }
    if (!(date in lastTime) || time > lastTime[date]) {
        lastTime[date] = time
        lastCall[date] = record
    }
}
END {
    print "Total calls = " total
    print ""
    for (date in firstCall) {
        print "Date: " date
        print "\tFirst call: " firstCall[date]
        print "\tLast call: " lastCall[date]
        print ""
    }
    print "Per-problem totals:"
    for (problem in problems)
        print "\t" problem ": " problems[problem]
    print ""
    print "Per-division totals:"
    for (division in divisions)
        print "\t" division ": " divisions[division]
}
