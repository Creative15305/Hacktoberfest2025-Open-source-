/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* dummy = new ListNode();  // Dummy node to simplify logic
        ListNode* curr = dummy;            // Pointer to build the result list
        int carry = 0;                     // To handle sum overflow > 9

        while (l1 || l2 || carry) {
            int sum = carry;               // Start with carry

            if (l1) {
                sum += l1->val;
                l1 = l1->next;
            }
            if (l2) {
                sum += l2->val;
                l2 = l2->next;
            }

            carry = sum / 10;              // Carry for next digit
            curr->next = new ListNode(sum % 10); // Store remainder digit
            curr = curr->next;
        }

        return dummy->next;                // Return the result (skip dummy)
    }
};
