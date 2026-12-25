class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:

        ans=set()

        for email in emails:
            name,domain=email.split('@')

            name=name.split('+')[0]
            name=name.replace('.','')

            ans.add(name + '@' + domain)

        return len(ans)

        