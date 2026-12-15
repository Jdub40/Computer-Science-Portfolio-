#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

typedef struct {
    char course_Name[80];
    char course_Sched[4];
    unsigned course_Hours;
    unsigned course_Size;
    char padding[4];
} COURSE;

int input(const char *prompt, char *line, int size)
{
    printf("%s\n", prompt);
    if (!fgets(line, size, stdin)) return 0;
    line[strcspn(line, "\r\n")] = '\0';
    return 1;
}

int main(void)
{
    FILE *fp = fopen("courses.dat", "r+b");
    COURSE course;
    char line[256], action;
    unsigned number;
    long offset;
    int exists;

    if (!fp) fp = fopen("courses.dat", "w+b");
    if (!fp) return 1;

    while (1) {
        printf("Enter one of the following actions or press CTRL-D to exit.\n"
               "C - create a new course record\n"
               "U - update an existing course record\n"
               "R - read an existing course record\n"
               "D - delete an existing course record\n");
        if (!fgets(line, sizeof(line), stdin)) break;
        action = toupper((unsigned char)line[0]);
        if (action != 'C' && action != 'U' && action != 'R' && action != 'D') {
            printf("ERROR: invalid option\n");
            continue;
        }
        if (!input(action == 'R' ? "Enter a CS course number:" : "Enter a course number:", line, sizeof(line))) break;
        number = (unsigned)strtoul(line, NULL, 10);
        offset = (long)number * sizeof(COURSE);
        memset(&course, 0, sizeof(course));
        if (fseek(fp, offset, SEEK_SET) != 0) break;
        exists = fread(&course, sizeof(course), 1, fp) == 1 && course.course_Hours != 0;
        if (action == 'C' && exists) {
            printf("ERROR: course already exists\n");
            continue;
        }
        if (action != 'C' && !exists) {
            printf("ERROR: course not found\n");
            continue;
        }
        if (action == 'R') {
            printf("Course number: %u\nCourse name: %s\nScheduled days: %s\nCredit hours: %u\nEnrolled Students: %u\n", number, course.course_Name, course.course_Sched, course.course_Hours, course.course_Size);
            continue;
        }
        if (action == 'D') {
            memset(&course, 0, sizeof(course));
        } else {
            if (action == 'C') memset(&course, 0, sizeof(course));
            if (!input("Enter a course name:", line, sizeof(line))) break;
            if (line[0]) {
                memset(course.course_Name, 0, sizeof(course.course_Name));
                strncpy(course.course_Name, line, sizeof(course.course_Name) - 1);
            }
            if (!input("Enter a course schedule:", line, sizeof(line))) break;
            if (line[0]) {
                memset(course.course_Sched, 0, sizeof(course.course_Sched));
                strncpy(course.course_Sched, line, sizeof(course.course_Sched) - 1);
            }
            if (!input("Enter course credit hours:", line, sizeof(line))) break;
            if (line[0]) course.course_Hours = (unsigned)strtoul(line, NULL, 10);
            if (!input("Enter course enrollment:", line, sizeof(line))) break;
            if (line[0]) course.course_Size = (unsigned)strtoul(line, NULL, 10);
        }
        if (fseek(fp, offset, SEEK_SET) != 0 || fwrite(&course, sizeof(course), 1, fp) != 1) break;
        fflush(fp);
        if (action == 'D') printf("%u was successfully deleted.\n", number);
    }
    fclose(fp);
    return 0;
}
